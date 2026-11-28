import csv
import random
from datetime import date
from pathlib import Path


SEED = 22026
ROW_COUNT = 10_000
OUTPUT = Path(__file__).with_name("synthetic_movies_raw.csv")

GENRES = [
    "Action",
    "Comedy",
    "Drama",
    "Thriller",
    "Horror",
    "Science Fiction",
    "Romance",
    "Animation",
    "Adventure",
]

GENRE_VARIANTS = {
    "Action": ["Action", "action", "ACTION"],
    "Comedy": ["Comedy", "comedy"],
    "Drama": ["Drama", "drama"],
    "Thriller": ["Thriller", "Suspense"],
    "Horror": ["Horror", "horror"],
    "Science Fiction": ["Science Fiction", "Sci-Fi", "Sci Fi"],
    "Romance": ["Romance", "Romantic"],
    "Animation": ["Animation", "Animated"],
    "Adventure": ["Adventure", "adventure"],
}

DIRECTORS = [
    "A. Director",
    "B. Director",
    "C. Director",
    "D. Director",
    "E. Director",
    "F. Director",
    "G. Director",
    "H. Director",
]

COMPANIES = [
    "North Star Pictures",
    "Golden Reel Studios",
    "Blue Lantern Films",
    "Silver Screen Entertainment",
    "Red Horizon Media",
]

COUNTRIES = ["USA", "United States", "US", "UK", "United Kingdom", "Canada", "India", "France"]
LANGUAGES = ["English", "Hindi", "French", "Spanish"]
CERTIFICATIONS = ["G", "PG", "PG-13", "R", "Not Rated"]


def pick_currency(randomizer):
    return randomizer.choices(["USD", "EUR", "GBP"], weights=[85, 10, 5], k=1)[0]


def movie_title(index):
    prefixes = ["The", "A", "Beyond", "Secret", "Last", "Lost", "Silent", "Bright"]
    nouns = ["Journey", "Signal", "Kingdom", "Promise", "Night", "Horizon", "Empire", "Legacy"]
    return f"{prefixes[index % len(prefixes)]} {nouns[(index // len(prefixes)) % len(nouns)]} {index:05d}"


def main():
    randomizer = random.Random(SEED)
    fieldnames = [
        "movie_id",
        "title",
        "release_date",
        "release_year",
        "genre",
        "director",
        "production_company",
        "budget",
        "domestic_revenue",
        "international_revenue",
        "worldwide_revenue",
        "imdb_rating",
        "vote_count",
        "runtime_minutes",
        "language",
        "country",
        "certification",
        "currency",
        "synthetic",
    ]

    rows = []
    for index in range(1, ROW_COUNT + 1):
        year = randomizer.randint(1980, 2025)
        month = randomizer.randint(1, 12)
        day = randomizer.randint(1, 28)
        canonical_genre = randomizer.choice(GENRES)
        genre = randomizer.choice(GENRE_VARIANTS[canonical_genre])
        budget = int(randomizer.triangular(5_000_000, 250_000_000, 45_000_000) / 100_000) * 100_000
        domestic = int(randomizer.triangular(100_000, 650_000_000, 45_000_000) / 100_000) * 100_000
        international = int(randomizer.triangular(100_000, 900_000_000, 55_000_000) / 100_000) * 100_000

        release_date = date(year, month, day).isoformat()
        release_year = year
        rating = round(randomizer.uniform(2.0, 9.2), 1)
        runtime = randomizer.randint(70, 180)

        if randomizer.random() < 0.04:
            release_date = ""
            release_year = randomizer.choice([0, 1900, year + randomizer.randint(1, 10)])
        if randomizer.random() < 0.08:
            budget = ""
        if randomizer.random() < 0.07:
            rating = ""
        if randomizer.random() < 0.02:
            budget = randomizer.choice([0, -randomizer.randint(100_000, 5_000_000)])
        if randomizer.random() < 0.03:
            rating = round(randomizer.uniform(-2.0, 12.0), 1)
        if randomizer.random() < 0.03:
            domestic = -domestic
        if randomizer.random() < 0.02:
            international = -international
        if randomizer.random() < 0.03:
            runtime = randomizer.choice([0, 5, 900])

        worldwide = domestic + international
        if randomizer.random() < 0.08:
            worldwide += randomizer.randint(-50_000_000, 50_000_000)

        rows.append({
            "movie_id": f"SYN-{index:05d}",
            "title": movie_title(index),
            "release_date": release_date,
            "release_year": release_year,
            "genre": genre,
            "director": randomizer.choice(DIRECTORS),
            "production_company": randomizer.choice(COMPANIES),
            "budget": budget,
            "domestic_revenue": domestic,
            "international_revenue": international,
            "worldwide_revenue": worldwide,
            "imdb_rating": rating,
            "vote_count": randomizer.randint(50, 2_500_000),
            "runtime_minutes": runtime,
            "language": randomizer.choice(LANGUAGES),
            "country": randomizer.choice(COUNTRIES),
            "certification": randomizer.choice(CERTIFICATIONS),
            "currency": pick_currency(randomizer),
            "synthetic": "TRUE",
        })

    duplicate_count = 250
    for offset in range(duplicate_count):
        source = rows[offset * 4].copy()
        source["movie_id"] = source["movie_id"]
        rows.append(source)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Generated {len(rows)} rows with seed {SEED}")
    print(f"Output: {OUTPUT}")


if __name__ == "__main__":
    main()
