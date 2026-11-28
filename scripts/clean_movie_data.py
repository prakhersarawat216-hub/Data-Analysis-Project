import csv
from datetime import datetime
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "synthetic" / "synthetic_movies_raw.csv"
PROCESSED = ROOT / "data" / "processed"
CLEANED = PROCESSED / "synthetic_movies_cleaned.csv"
QUALITY = ROOT / "reports" / "synthetic_data_quality_report.csv"
ISSUE_LOG = ROOT / "reports" / "cleaning_issue_log.csv"

GENRE_MAP = {
    "action": "Action",
    "comedy": "Comedy",
    "drama": "Drama",
    "thriller": "Thriller",
    "suspense": "Thriller",
    "horror": "Horror",
    "science fiction": "Science Fiction",
    "sci-fi": "Science Fiction",
    "sci fi": "Science Fiction",
    "romance": "Romance",
    "romantic": "Romance",
    "animation": "Animation",
    "animated": "Animation",
    "adventure": "Adventure",
}

COUNTRY_MAP = {
    "USA": "United States",
    "US": "United States",
    "United States": "United States",
    "UK": "United Kingdom",
    "United Kingdom": "United Kingdom",
}


def to_float(value):
    try:
        value = str(value).strip()
        return float(value) if value else None
    except (TypeError, ValueError):
        return None


def to_int(value):
    result = to_float(value)
    return int(result) if result is not None and result.is_integer() else None


def issue(row_issue, rule, rows, explanation):
    return {
        "issue": row_issue,
        "rule_applied": rule,
        "rows_affected": rows,
        "explanation": explanation,
    }


def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"Raw dataset not found: {INPUT}")

    raw_frame = pd.read_csv(INPUT, keep_default_na=False)
    fieldnames = list(raw_frame.columns)
    rows = raw_frame.to_dict("records")

    issues = []
    duplicate_count = int(raw_frame["movie_id"].duplicated().sum())
    issues.append(issue("Duplicate movie records", "Keep the first occurrence of each movie_id", duplicate_count,
                        "Duplicate occurrences are removed from cleaned output."))

    # Normalize categories and validate values.
    counts = {
        "missing_budget": 0,
        "invalid_budget": 0,
        "missing_rating": 0,
        "invalid_rating": 0,
        "negative_revenue": 0,
        "invalid_date": 0,
        "invalid_year": 0,
        "invalid_runtime": 0,
        "revenue_mismatch": 0,
        "genre_normalized": 0,
        "country_normalized": 0,
    }

    cleaned = []
    seen_ids = set()
    for row in rows:
        movie_id = (row.get("movie_id") or "").strip()
        if movie_id in seen_ids:
            continue
        seen_ids.add(movie_id)

        genre = (row.get("genre") or "").strip()
        normalized_genre = GENRE_MAP.get(genre.lower())
        if normalized_genre:
            if normalized_genre != genre:
                counts["genre_normalized"] += 1
            row["genre"] = normalized_genre

        country = (row.get("country") or "").strip()
        normalized_country = COUNTRY_MAP.get(country)
        if normalized_country:
            if normalized_country != country:
                counts["country_normalized"] += 1
            row["country"] = normalized_country

        budget = to_float(row.get("budget"))
        if budget is None:
            counts["missing_budget"] += 1
        elif budget <= 0:
            counts["invalid_budget"] += 1
            budget = None
        row["budget"] = "" if budget is None else str(int(budget))

        domestic = to_float(row.get("domestic_revenue"))
        international = to_float(row.get("international_revenue"))
        worldwide = to_float(row.get("worldwide_revenue"))
        if domestic is not None and domestic < 0:
            counts["negative_revenue"] += 1
            domestic = None
        if international is not None and international < 0:
            counts["negative_revenue"] += 1
            international = None
        row["domestic_revenue"] = "" if domestic is None else str(int(domestic))
        row["international_revenue"] = "" if international is None else str(int(international))

        rating = to_float(row.get("imdb_rating"))
        if rating is None:
            counts["missing_rating"] += 1
        elif rating < 0 or rating > 10:
            counts["invalid_rating"] += 1
            rating = None
        row["imdb_rating"] = "" if rating is None else str(rating)

        vote_count = to_int(row.get("vote_count"))
        row["vote_count"] = "" if vote_count is None or vote_count < 0 else str(vote_count)

        runtime = to_int(row.get("runtime_minutes"))
        if runtime is not None and (runtime < 40 or runtime > 300):
            counts["invalid_runtime"] += 1
            runtime = None
        row["runtime_minutes"] = "" if runtime is None else str(runtime)

        release_date = (row.get("release_date") or "").strip()
        parsed_date = None
        if release_date:
            try:
                parsed_date = datetime.strptime(release_date, "%Y-%m-%d").date()
            except ValueError:
                parsed_date = None
        if parsed_date is None:
            counts["invalid_date"] += 1
            row["release_date"] = ""
            release_year = None
        else:
            release_year = parsed_date.year

        stated_year = to_int(row.get("release_year"))
        if stated_year is not None and (stated_year < 1888 or stated_year > 2025):
            counts["invalid_year"] += 1
            stated_year = None
        if parsed_date is not None and stated_year is not None and parsed_date.year != stated_year:
            counts["invalid_year"] += 1
            stated_year = parsed_date.year
        if parsed_date is None and stated_year is not None:
            release_year = stated_year
        row["release_year"] = "" if release_year is None else str(release_year)

        reconciliation = "NOT_CHECKABLE"
        if domestic is not None and international is not None:
            calculated_worldwide = domestic + international
            if worldwide is not None and abs(worldwide - calculated_worldwide) > 0.01:
                counts["revenue_mismatch"] += 1
                reconciliation = "MISMATCH"
            else:
                reconciliation = "MATCH"

        row["worldwide_revenue"] = "" if worldwide is None or worldwide < 0 else str(int(worldwide))
        row["profit"] = ""
        row["roi_pct"] = ""
        if budget is not None and worldwide is not None and worldwide >= 0:
            profit = worldwide - budget
            row["profit"] = str(int(profit))
            row["roi_pct"] = f"{(profit / budget) * 100:.6f}"
        row["revenue_reconciliation"] = reconciliation
        row["cleaning_status"] = "FLAGGED" if reconciliation == "MISMATCH" or rating is None or budget is None else "VALID"
        cleaned.append(row)

    extra_fields = ["profit", "roi_pct", "revenue_reconciliation", "cleaning_status"]
    PROCESSED.mkdir(parents=True, exist_ok=True)
    cleaned_frame = pd.DataFrame(cleaned, columns=list(fieldnames) + extra_fields)
    cleaned_frame.to_csv(CLEANED, index=False)

    issues.extend([
        issue("Missing budgets", "Retain missing value; do not impute", counts["missing_budget"], "Blank budgets remain blank and are excluded from ROI."),
        issue("Invalid budgets", "Set non-positive budgets to blank", counts["invalid_budget"], "Negative and zero budgets are not usable financial values."),
        issue("Missing ratings", "Retain missing value", counts["missing_rating"], "Missing ratings are excluded from rating averages."),
        issue("Ratings outside 0-10", "Set out-of-range ratings to blank", counts["invalid_rating"], "Invalid ratings are not replaced with defaults."),
        issue("Negative revenue", "Set negative regional revenue to blank", counts["negative_revenue"], "Negative values are invalid and excluded."),
        issue("Invalid release dates", "Set unparsable dates to blank", counts["invalid_date"], "No assumed date is created."),
        issue("Invalid or inconsistent release years", "Flag and derive year from valid date when possible", counts["invalid_year"], "Year and date consistency is enforced where dates exist."),
        issue("Invalid runtimes", "Set runtime outside 40-300 minutes to blank", counts["invalid_runtime"], "Unrealistic runtimes are excluded."),
        issue("Worldwide revenue mismatch", "Retain reported value and add mismatch status", counts["revenue_mismatch"], "Reported revenue is not silently rewritten."),
        issue("Inconsistent genres", "Map known capitalization and Sci-Fi variants", counts["genre_normalized"], "Canonical genre labels are applied."),
        issue("Inconsistent countries", "Map USA/US and UK/United Kingdom", counts["country_normalized"], "Canonical country labels are applied."),
    ])

    ROOT.joinpath("reports").mkdir(parents=True, exist_ok=True)
    with QUALITY.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["metric", "value"])
        writer.writerow(["raw_rows", len(rows)])
        writer.writerow(["cleaned_rows", len(cleaned)])
        writer.writerow(["duplicates_removed", len(rows) - len(cleaned)])
        for key, value in counts.items():
            writer.writerow([key, value])

    with ISSUE_LOG.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["issue", "rule_applied", "rows_affected", "explanation"])
        writer.writeheader()
        writer.writerows(issues)

    print(f"Raw rows: {len(rows)}")
    print(f"Cleaned rows: {len(cleaned)}")
    print(f"Duplicates removed: {len(rows) - len(cleaned)}")
    print(f"Cleaned data: {CLEANED}")


if __name__ == "__main__":
    main()
