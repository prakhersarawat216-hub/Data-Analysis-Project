import csv
from pathlib import Path

import openpyxl
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "synthetic" / "synthetic_movies_raw.csv"
CLEANED = ROOT / "data" / "processed" / "synthetic_movies_cleaned.csv"
DICT = ROOT / "docs" / "data_dictionary.md"
QUALITY = ROOT / "reports" / "synthetic_data_quality_report.csv"
OUTPUT = ROOT / "excel" / "Movie_Analysis.xlsx"


def read_csv(path):
    with path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)


def add_table_sheet(workbook, name, fieldnames, rows):
    sheet = workbook.create_sheet(name)
    sheet.append(fieldnames)
    for row in rows:
        sheet.append([row.get(field) for field in fieldnames])

    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions
    for column in range(1, sheet.max_column + 1):
        sheet.column_dimensions[openpyxl.utils.get_column_letter(column)].width = 16
    sheet.column_dimensions["B"].width = 24
    sheet.column_dimensions["M"].width = 18
    return sheet


def main():
    raw_fields, raw_rows = read_csv(RAW)
    clean_fields, clean_rows = read_csv(CLEANED)

    workbook = Workbook()
    workbook.remove(workbook.active)

    raw_sheet = add_table_sheet(workbook, "Raw_Data", raw_fields, raw_rows)
    clean_sheet = add_table_sheet(workbook, "Cleaned_Data", clean_fields, clean_rows)

    dict_sheet = workbook.create_sheet("Data_Dictionary")
    dict_sheet.append(["Column name", "Description", "Data type", "Missing-value rule", "Validation rule"])
    dict_lines = DICT.read_text(encoding="utf-8").splitlines()
    for line in dict_lines:
        if line.startswith("| ") and not line.startswith("| Column") and not set(line.strip("| ").strip()) == {"-"}:
            parts = [part.strip() for part in line.strip("|").split("|")]
            if len(parts) >= 7:
                dict_sheet.append([parts[0], parts[1], parts[2], parts[4], parts[6]])
    for cell in dict_sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
    dict_sheet.freeze_panes = "A2"
    dict_sheet.auto_filter.ref = dict_sheet.dimensions
    for column, width in enumerate([24, 38, 18, 28, 52], start=1):
        dict_sheet.column_dimensions[openpyxl.utils.get_column_letter(column)].width = width

    quality_fields, quality_rows = read_csv(QUALITY)
    add_table_sheet(workbook, "Data_Quality", quality_fields, quality_rows)

    kpi_sheet = workbook.create_sheet("KPI_Summary")
    kpi_sheet.append(["KPI", "Value", "Definition"])
    kpi_sheet.append(["Total Movies", f'=COUNTA(Cleaned_Data!A2:A{clean_sheet.max_row})', "Count of cleaned movie records"])
    kpi_sheet.append(["Total Worldwide Revenue", f'=SUM(Cleaned_Data!K2:K{clean_sheet.max_row})', "Sum of reported worldwide revenue"])
    kpi_sheet.append(["Average IMDb Rating", f'=AVERAGE(Cleaned_Data!L2:L{clean_sheet.max_row})', "Average valid rating"])
    kpi_sheet.append(["Average Budget", f'=AVERAGE(Cleaned_Data!H2:H{clean_sheet.max_row})', "Average valid budget"])
    kpi_sheet.append(["Median Worldwide Revenue", f'=MEDIAN(Cleaned_Data!K2:K{clean_sheet.max_row})', "Median worldwide revenue"])
    kpi_sheet.append(["Total Profit", f'=SUM(Cleaned_Data!T2:T{clean_sheet.max_row})', "Worldwide revenue minus budget"])
    kpi_sheet.append(["Average ROI (%)", f'=AVERAGE(Cleaned_Data!U2:U{clean_sheet.max_row})', "Valid positive-budget ROI"])
    for cell in kpi_sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
    kpi_sheet.column_dimensions["A"].width = 28
    kpi_sheet.column_dimensions["B"].width = 22
    kpi_sheet.column_dimensions["C"].width = 55

    pivot_sheet = workbook.create_sheet("Pivot_Analysis")
    pivot_sheet.append(["Genre", "Movie Count", "Average Rating", "Total Worldwide Revenue"])
    genre_totals = {}
    for row in clean_rows:
        genre = row["genre"]
        if genre not in genre_totals:
            genre_totals[genre] = {"count": 0, "rating": [], "revenue": []}
        genre_totals[genre]["count"] += 1
        try:
            if row["imdb_rating"]:
                genre_totals[genre]["rating"].append(float(row["imdb_rating"]))
            if row["worldwide_revenue"]:
                genre_totals[genre]["revenue"].append(float(row["worldwide_revenue"]))
        except ValueError:
            pass
    for genre in sorted(genre_totals):
        stats = genre_totals[genre]
        average_rating = sum(stats["rating"]) / len(stats["rating"]) if stats["rating"] else ""
        total_revenue = sum(stats["revenue"]) if stats["revenue"] else 0
        pivot_sheet.append([genre, stats["count"], average_rating, total_revenue])
    for cell in pivot_sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
    pivot_sheet.freeze_panes = "A2"
    pivot_sheet.auto_filter.ref = pivot_sheet.dimensions

    dashboard = workbook.create_sheet("Dashboard")
    dashboard["A1"] = "Movie Ratings and Box-Office Analysis"
    dashboard["A1"].font = Font(size=18, bold=True, color="1F4E78")
    dashboard["A3"] = "Synthetic development data"

    dashboard["A5"] = "Total Movies"
    dashboard["B5"] = "=KPI_Summary!B2"
    dashboard["A6"] = "Total Worldwide Revenue"
    dashboard["B6"] = "=KPI_Summary!B3"
    dashboard["A7"] = "Average Rating"
    dashboard["B7"] = "=KPI_Summary!B4"
    dashboard["A8"] = "Average Budget"
    dashboard["B8"] = "=KPI_Summary!B5"

    chart = BarChart()
    chart.type = "col"
    chart.title = "Movie Count by Genre"
    chart.y_axis.title = "Movie Count"
    chart.x_axis.title = "Genre"
    chart.add_data(Reference(pivot_sheet, min_col=2, min_row=1, max_row=pivot_sheet.max_row), titles_from_data=True)
    chart.set_categories(Reference(pivot_sheet, min_col=1, min_row=2, max_row=pivot_sheet.max_row))
    dashboard.add_chart(chart, "D3")

    revenue_chart = BarChart()
    revenue_chart.type = "col"
    revenue_chart.title = "Revenue by Genre"
    revenue_chart.add_data(Reference(pivot_sheet, min_col=4, min_row=1, max_row=pivot_sheet.max_row), titles_from_data=True)
    revenue_chart.set_categories(Reference(pivot_sheet, min_col=1, min_row=2, max_row=pivot_sheet.max_row))
    dashboard.add_chart(revenue_chart, "D18")

    dashboard.conditional_formatting.add(
        "B5:B8",
        ColorScaleRule(start_type="min", start_color="FFF2CC",
                       mid_type="percentile", mid_value=50, mid_color="F4B183",
                       end_type="max", end_color="70AD47"),
    )
    dashboard.freeze_panes = "A5"

    validation = DataValidation(type="list", formula1='"Action,Comedy,Drama,Thriller,Horror,Science Fiction,Romance,Animation,Adventure"', allow_blank=True)
    clean_sheet.add_data_validation(validation)
    validation.add("E2:E10001")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(OUTPUT)
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()
