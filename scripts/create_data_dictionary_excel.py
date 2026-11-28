import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo


ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "synthetic" / "synthetic_movies_raw.csv"
OUTPUT = ROOT / "excel" / "Movie_Analysis_Data_Dictionary.xlsx"

SCHEMA = [
    ("movie_id", "Unique synthetic movie identifier", "String", "None", "Missing is invalid", "Required; duplicate detection is performed, not silently removed"),
    ("title", "Synthetic display title", "String", "None", "Missing is invalid", "Trim whitespace and preserve for display"),
    ("release_date", "Synthetic release date", "ISO date string", "Calendar date", "Blank is retained and flagged", "Valid ISO YYYY-MM-DD and must match release_year"),
    ("release_year", "Year component of release", "Integer/string", "Year", "Blank or 0 is invalid", "Four-digit year, generally 1888-2025"),
    ("genre", "Genre label", "String", "None", "Missing is invalid", "Map capitalization and Sci-Fi variants to canonical values"),
    ("director", "Director name", "String", "None", "Missing is invalid", "Trim whitespace; synthetic names are labels"),
    ("production_company", "Production-company name", "String", "None", "Missing is invalid", "Trim whitespace and normalize repeated labels"),
    ("budget", "Production budget", "Numeric/string", "Source currency", "Blank retained; 0 or negative invalid", "Greater than 0 before ROI"),
    ("domestic_revenue", "Revenue in domestic market", "Numeric/string", "Source currency", "Blank retained", "Greater than or equal to 0 when present"),
    ("international_revenue", "Revenue outside domestic market", "Numeric/string", "Source currency", "Blank retained", "Greater than or equal to 0 when present"),
    ("worldwide_revenue", "Reported worldwide revenue", "Numeric/string", "Source currency", "Blank retained", "Domestic plus international reconciliation; mismatch flagged"),
    ("imdb_rating", "Synthetic 0-10 audience rating", "Numeric/string", "Rating points, 0-10", "Blank retained and excluded", "Value from 0 to 10 inclusive"),
    ("vote_count", "Number of rating votes", "Integer", "Votes", "Missing or negative invalid", "Use for minimum-vote ranking; non-negative"),
    ("runtime_minutes", "Movie duration", "Integer/string", "Minutes", "Missing or 0 invalid", "Expected testing range: 40-300"),
    ("language", "Primary language label", "String", "None", "Missing is invalid", "Trim and map known capitalization variants"),
    ("country", "Country or production country label", "String", "None", "Missing is invalid", "Map USA/US/United States and UK/United Kingdom"),
    ("certification", "Rating or certification category", "String", "None", "Missing allowed only with Not Rated", "G, PG, PG-13, R, or Not Rated"),
    ("currency", "Financial source currency", "ISO-like code", "Currency code", "Missing invalid for financial rows", "USD, EUR, or GBP; normalize before comparisons"),
    ("synthetic", "Dataset provenance label", "Boolean string", "None", "Missing is invalid", "Must remain TRUE for every synthetic record"),
]


def first_examples():
    with CSV_PATH.open("r", newline="", encoding="utf-8") as handle:
        return next(csv.DictReader(handle))


def main():
    examples = first_examples()
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Data_Dictionary"
    headers = ["Column name", "Description", "Data type", "Example value", "Unit or currency", "Missing-value rules", "Validation rules"]
    sheet.append(headers)

    for column, description, data_type, unit, missing_rule, validation in SCHEMA:
        sheet.append([column, description, data_type, examples[column], unit, missing_rule, validation])

    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
        cell.alignment = Alignment(horizontal="center")

    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions
    sheet.column_dimensions["A"].width = 24
    sheet.column_dimensions["B"].width = 38
    sheet.column_dimensions["C"].width = 18
    sheet.column_dimensions["D"].width = 22
    sheet.column_dimensions["E"].width = 22
    sheet.column_dimensions["F"].width = 36
    sheet.column_dimensions["G"].width = 52

    for row in sheet.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    sheet.row_dimensions[1].height = 24

    table = Table(displayName="MovieDataDictionary", ref=f"A1:G{sheet.max_row}")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True, showColumnStripes=False)
    sheet.add_table(table)

    source_sheet = workbook.create_sheet("Source")
    source_sheet.append(["Source file", str(CSV_PATH.relative_to(ROOT))])
    source_sheet.append(["Data provenance", "Synthetic test data"])
    source_sheet.append(["Synthetic flag", "TRUE"])
    source_sheet.append(["Row count", "10250"])
    source_sheet.append(["Fixed seed", "22026"])
    source_sheet.freeze_panes = "A2"
    source_sheet.column_dimensions["A"].width = 24
    source_sheet.column_dimensions["B"].width = 70

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(OUTPUT)
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()
