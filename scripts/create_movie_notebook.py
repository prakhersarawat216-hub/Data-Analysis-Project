import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks" / "Movie_Analysis.ipynb"


def markdown(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(True)}


def code(text):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": text.splitlines(True)}


def main():
    cells = [
        markdown("# Movie Ratings and Box-Office Analysis\n\n**Developer:** Prakher Sarawat\n\nThis notebook analyzes a clearly labelled synthetic movie dataset for data-cleaning practice and exploratory analysis."),
        markdown("## 1. Project Introduction\n\nThe project examines movie ratings and commercial performance across genres, release years, directors, production companies, budgets, and worldwide revenue."),
        markdown("## 2. Dataset Description\n\nThe 10,000-row cleaned dataset is synthetic and must not be presented as real industry statistics. Financial values can contain mixed source currencies."),
        code("from pathlib import Path\nimport pandas as pd\nimport matplotlib.pyplot as plt\n\nROOT = Path('..') if Path.cwd().name == 'notebooks' else Path('.')\nCLEANED = ROOT / 'data' / 'processed' / 'synthetic_movies_cleaned.csv'\nprint(CLEANED.resolve())"),
        markdown("## 3. Data Loading"),
        code("df = pd.read_csv(CLEANED)\nprint('Rows:', len(df))\nprint('Columns:', len(df.columns))\ndf.head()"),
        markdown("## 4. Data Inspection"),
        code("df.info()\nprint('Duplicate IDs:', df['movie_id'].duplicated().sum())\nprint('Missing ratings:', df['imdb_rating'].isna().sum())\nprint('Missing budgets:', df['budget'].isna().sum())"),
        markdown("## 5. Data Cleaning Verification\n\nCleaning has already been performed by the project pipeline. The notebook verifies that duplicate IDs are gone, ratings are within range, budgets are positive or missing, and revenue mismatches remain visible."),
        code("valid_ratings = df['imdb_rating'].dropna()\nprint('Rating range:', (valid_ratings.min(), valid_ratings.max()))\nprint('Negative or zero budgets:', ((df['budget'].dropna()) <= 0).sum())\nprint('Revenue mismatch rows:', (df['revenue_reconciliation'] == 'MISMATCH').sum())"),
        markdown("## 6. Exploratory Data Analysis\n\nThe section below calculates core KPIs. Mixed synthetic currencies are not normalized."),
        code("kpis = {\n    'total_movies': len(df),\n    'total_worldwide_revenue': df['worldwide_revenue'].sum(skipna=True),\n    'average_budget': df['budget'].mean(),\n    'average_rating': df['imdb_rating'].mean(),\n    'median_worldwide_revenue': df['worldwide_revenue'].median(),\n}\nkpis"),
        code("genre_revenue = df.groupby('genre')['worldwide_revenue'].mean().sort_values(ascending=False)\ngenre_rating = df.groupby('genre')['imdb_rating'].mean().sort_values(ascending=False)\nprint('Average revenue by genre:\\n', genre_revenue)\nprint('\\nAverage rating by genre:\\n', genre_rating)"),
        code("valid = df[df['budget'].notna() & df['worldwide_revenue'].notna() & (df['budget'] > 0)]\ncorrelation = valid['budget'].corr(valid['worldwide_revenue'])\nprint('Budget-revenue correlation:', round(correlation, 4))"),
        markdown("## 7. Statistical Analysis\n\nThe Pearson correlation measures linear association for valid budget/revenue pairs. It does not prove causation."),
        code("print('Minimum valid rating:', df['imdb_rating'].min())\nprint('Maximum valid rating:', df['imdb_rating'].max())\nprint('Valid-rated count:', df['imdb_rating'].notna().sum())"),
        markdown("## 8. Visualizations"),
        code("yearly = df.dropna(subset=['release_year','worldwide_revenue']).groupby('release_year')['worldwide_revenue'].sum()\nplt.figure(figsize=(12,5))\nplt.plot(yearly.index, yearly.values, marker='o')\nplt.title('Worldwide Revenue by Year')\nplt.xlabel('Release Year')\nplt.ylabel('Worldwide Revenue')\nplt.tight_layout()\nplt.show()"),
        code("genre_revenue.plot(kind='barh', figsize=(10,6), title='Average Worldwide Revenue by Genre')\nplt.xlabel('Average Worldwide Revenue')\nplt.gca().invert_yaxis()\nplt.tight_layout()\nplt.show()"),
        code("plt.figure(figsize=(8,6))\nplt.scatter(valid['budget'].head(3000), valid['worldwide_revenue'].head(3000), alpha=0.4)\nplt.title('Budget Versus Worldwide Revenue')\nplt.xlabel('Budget')\nplt.ylabel('Worldwide Revenue')\nplt.tight_layout()\nplt.show()"),
        markdown("## 9. Key Findings\n\n- The notebook reports totals and trends using the cleaned synthetic records.\n- Highly rated titles are evaluated separately from high-revenue titles.\n- Revenue mismatches remain flagged rather than corrected silently.\n- Currency values are not normalized."),
        markdown("## 10. Business Recommendations\n\nUse a real, licensed dataset with a documented base currency before commercial decisions. Add marketing and distribution costs for a true profit model. Apply a minimum vote threshold when ranking ratings."),
        markdown("## 11. Conclusion\n\nThis notebook demonstrates reproducible movie-data loading, cleaning verification, EDA, and visual analysis. It is suitable for a portfolio and academic viva when synthetic limitations are stated clearly."),
    ]
    NOTEBOOK.parent.mkdir(parents=True, exist_ok=True)
    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    NOTEBOOK.write_text(json.dumps(notebook, indent=2), encoding="utf-8")
    print(f"Created {NOTEBOOK}")


if __name__ == "__main__":
    main()
