import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


ROOT = Path(__file__).resolve().parents[1]
CLEANED = ROOT / "data" / "processed" / "synthetic_movies_cleaned.csv"
CHART_DIR = ROOT / "reports" / "charts"
KPI_FILE = ROOT / "reports" / "kpis.json"

sns.set_theme(style="whitegrid")


def main():
    df = pd.read_csv(CLEANED)

    financial = df[
        df["budget"].notna()
        & df["worldwide_revenue"].notna()
        & (df["budget"] > 0)
    ]
    valid_ratings = df[
        df["imdb_rating"].notna()
        & df["vote_count"].notna()
        & (df["vote_count"] >= 100_000)
    ]

    kpis = {
        "total_movies": int(len(df)),
        "total_worldwide_revenue": float(df["worldwide_revenue"].sum(skipna=True)),
        "average_movie_budget": float(df["budget"].mean()),
        "average_imdb_rating": float(df["imdb_rating"].mean()),
        "median_worldwide_revenue": float(df["worldwide_revenue"].median()),
        "highest_grossing_movie": df.loc[
            df["worldwide_revenue"].idxmax(), "title"
        ] if df["worldwide_revenue"].notna().any() else None,
        "highest_grossing_revenue": float(df["worldwide_revenue"].max()),
        "highest_rated_movie_min_100k_votes": (
            valid_ratings.loc[
                valid_ratings["imdb_rating"].idxmax(), "title"
            ] if not valid_ratings.empty else None
        ),
        "highest_rated_movie_value": (
            float(valid_ratings["imdb_rating"].max())
            if not valid_ratings.empty else None
        ),
        "average_revenue_by_genre": {
            str(k): float(v)
            for k, v in df.groupby("genre")["worldwide_revenue"].mean().dropna().sort_values(ascending=False).items()
        },
        "average_rating_by_genre": {
            str(k): float(v)
            for k, v in df.groupby("genre")["imdb_rating"].mean().dropna().sort_values(ascending=False).items()
        },
        "budget_revenue_correlation": (
            float(financial["budget"].corr(financial["worldwide_revenue"]))
            if len(financial) >= 2 else None
        ),
        "currency_note": "Synthetic values contain mixed source currencies. Aggregates are not currency-normalized.",
        "profit_definition": "Worldwide revenue minus budget; valid only for rows with valid positive budgets.",
        "roi_definition": "((Worldwide revenue - Budget) / Budget) * 100; ROI is null for missing or non-positive budgets.",
    }

    CHART_DIR.mkdir(parents=True, exist_ok=True)
    KPI_FILE.parent.mkdir(parents=True, exist_ok=True)
    KPI_FILE.write_text(json.dumps(kpis, indent=2), encoding="utf-8")

    yearly = df.dropna(subset=["release_year", "worldwide_revenue"]).groupby("release_year")["worldwide_revenue"].sum()
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(yearly.index, yearly.values, marker="o", linewidth=2)
    ax.set_title("Worldwide Revenue by Release Year")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Worldwide Revenue")
    ax.ticklabel_format(axis="y", style="plain")
    fig.tight_layout()
    fig.savefig(CHART_DIR / "revenue_by_year.png", dpi=150)
    plt.close(fig)

    genre_revenue = df.groupby("genre")["worldwide_revenue"].mean().dropna().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(12, 7))
    sns.barplot(x=genre_revenue.values, y=genre_revenue.index, ax=ax, hue=genre_revenue.index, legend=False)
    ax.set_title("Average Worldwide Revenue by Genre")
    ax.set_xlabel("Average Worldwide Revenue")
    ax.set_ylabel("Genre")
    fig.tight_layout()
    fig.savefig(CHART_DIR / "revenue_by_genre.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 7))
    sns.scatterplot(
        data=financial.sample(min(len(financial), 3000), random_state=22026),
        x="budget",
        y="worldwide_revenue",
        alpha=0.45,
        ax=ax,
    )
    ax.set_title("Budget Versus Worldwide Revenue")
    ax.set_xlabel("Budget")
    ax.set_ylabel("Worldwide Revenue")
    fig.tight_layout()
    fig.savefig(CHART_DIR / "budget_vs_revenue.png", dpi=150)
    plt.close(fig)

    top_movies = df.dropna(subset=["worldwide_revenue"]).nlargest(10, "worldwide_revenue")
    fig, ax = plt.subplots(figsize=(12, 7))
    sns.barplot(
        data=top_movies,
        x="worldwide_revenue",
        y="title",
        ax=ax,
        hue="title",
        legend=False,
    )
    ax.set_title("Top 10 Movies by Worldwide Revenue")
    ax.set_xlabel("Worldwide Revenue")
    ax.set_ylabel("Movie")
    fig.tight_layout()
    fig.savefig(CHART_DIR / "top_10_movies.png", dpi=150)
    plt.close(fig)

    print(json.dumps(kpis, indent=2))
    print(f"Charts saved to: {CHART_DIR}")


if __name__ == "__main__":
    main()
