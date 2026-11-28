from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT = Path(__file__).resolve().parents[1]
CLEANED = ROOT / "data" / "processed" / "synthetic_movies_cleaned.csv"

st.set_page_config(
    page_title="Movie Ratings and Box-Office Analysis",
    page_icon="🎬",
    layout="wide",
)

st.markdown(
    """
    <style>
    .metric-card {padding: 1rem; border-radius: 12px; background: #111827; color: white;}
    </style>
    """,
    unsafe_allow_html=True,
)

@st.cache_data
def load_data():
    return pd.read_csv(CLEANED)


df = load_data()

st.sidebar.title("Movie Analytics")
st.sidebar.caption("Synthetic development data")

release_years = sorted(df["release_year"].dropna().astype(int).unique())
genres = sorted(df["genre"].dropna().unique())
directors = sorted(df["director"].dropna().unique())
companies = sorted(df["production_company"].dropna().unique())
countries = sorted(df["country"].dropna().unique())
languages = sorted(df["language"].dropna().unique())

year_options = st.sidebar.multiselect("Release year", release_years)
genre_options = st.sidebar.multiselect("Genre", genres)
director_options = st.sidebar.multiselect("Director", directors)
company_options = st.sidebar.multiselect("Production company", companies)
country_options = st.sidebar.multiselect("Country", countries)
language_options = st.sidebar.multiselect("Language", languages)
rating_range = st.sidebar.slider(
    "IMDb rating range",
    0.0,
    10.0,
    (0.0, 10.0),
    0.1,
)
revenue_max = float(df["worldwide_revenue"].max(skipna=True))
revenue_range = st.sidebar.slider(
    "Worldwide revenue range",
    0.0,
    revenue_max,
    (0.0, revenue_max),
)

filtered = df.copy()
if year_options:
    filtered = filtered[filtered["release_year"].isin(year_options)]
if genre_options:
    filtered = filtered[filtered["genre"].isin(genre_options)]
if director_options:
    filtered = filtered[filtered["director"].isin(director_options)]
if company_options:
    filtered = filtered[filtered["production_company"].isin(company_options)]
if country_options:
    filtered = filtered[filtered["country"].isin(country_options)]
if language_options:
    filtered = filtered[filtered["language"].isin(language_options)]
filtered = filtered[
    filtered["imdb_rating"].isna()
    | (
        filtered["imdb_rating"].between(rating_range[0], rating_range[1])
    )
]
filtered = filtered[
    filtered["worldwide_revenue"].isna()
    | filtered["worldwide_revenue"].between(revenue_range[0], revenue_range[1])
]

pages = [
    "Overview",
    "Box-Office Analysis",
    "Movie Ratings Analysis",
    "Genre Analysis",
    "Director and Production Company Analysis",
    "Movie Explorer",
    "Data Quality",
]
page = st.sidebar.radio("Page", pages)

st.title("🎬 Movie Ratings and Box-Office Analysis")
st.caption("Synthetic project data — not actual industry statistics")

if page == "Overview":
    k1, k2, k3 = st.columns(3)
    k4, k5, k6 = st.columns(3)
    k1.metric("Total Movies", f"{len(filtered):,}")
    k2.metric("Total Worldwide Revenue", f"{filtered['worldwide_revenue'].sum(skipna=True):,.0f}")
    k3.metric("Average IMDb Rating", f"{filtered['imdb_rating'].mean():.2f}")
    k4.metric("Average Movie Budget", f"{filtered['budget'].mean():,.0f}")
    k5.metric("Total Profit", f"{filtered['profit'].sum(skipna=True):,.0f}")
    top = filtered.dropna(subset=["worldwide_revenue"]).nlargest(1, "worldwide_revenue")
    k6.metric("Highest-Grossing Movie", top.iloc[0]["title"] if not top.empty else "No result")

    annual = (
        filtered.dropna(subset=["release_year", "worldwide_revenue"])
        .groupby("release_year", as_index=False)["worldwide_revenue"].sum()
    )
    st.plotly_chart(
        px.line(annual, x="release_year", y="worldwide_revenue", markers=True,
                title="Worldwide Revenue by Year"),
        use_container_width=True,
    )
    st.download_button(
        "Download filtered data",
        filtered.to_csv(index=False).encode("utf-8"),
        file_name="filtered_movie_data.csv",
        mime="text/csv",
    )

elif page == "Box-Office Analysis":
    top = filtered.dropna(subset=["worldwide_revenue"]).nlargest(10, "worldwide_revenue")
    st.plotly_chart(
        px.bar(top, x="worldwide_revenue", y="title", orientation="h",
               title="Top 10 Highest-Grossing Movies"),
        use_container_width=True,
    )
    genre = (
        filtered.dropna(subset=["worldwide_revenue"])
        .groupby("genre", as_index=False)["worldwide_revenue"].sum()
        .sort_values("worldwide_revenue", ascending=False)
    )
    st.plotly_chart(
        px.bar(genre, x="genre", y="worldwide_revenue",
               title="Worldwide Revenue by Genre"),
        use_container_width=True,
    )
    scatter = filtered.dropna(subset=["budget", "worldwide_revenue"])
    st.plotly_chart(
        px.scatter(scatter, x="budget", y="worldwide_revenue",
                   hover_data=["title", "genre", "director"],
                   title="Budget Versus Worldwide Revenue"),
        use_container_width=True,
    )
    market = (
        filtered[["domestic_revenue", "international_revenue"]].sum()
        .rename_axis("Market").reset_index(name="Revenue")
    )
    st.plotly_chart(
        px.bar(market, x="Market", y="Revenue",
               title="Domestic Versus International Revenue"),
        use_container_width=True,
    )

elif page == "Movie Ratings Analysis":
    rated = filtered.dropna(subset=["imdb_rating", "vote_count"])
    top_rated = rated[rated["vote_count"] >= 100_000].nlargest(10, "imdb_rating")
    st.plotly_chart(
        px.bar(top_rated, x="imdb_rating", y="title", orientation="h",
               title="Top-Rated Movies (Minimum 100,000 Votes)",
               hover_data=["vote_count"]),
        use_container_width=True,
    )
    st.plotly_chart(
        px.histogram(rated, x="imdb_rating", nbins=20,
                     title="IMDb Rating Distribution"),
        use_container_width=True,
    )
    st.plotly_chart(
        px.scatter(rated, x="imdb_rating", y="worldwide_revenue",
                   hover_data=["title", "genre", "vote_count"],
                   title="Rating Versus Worldwide Revenue"),
        use_container_width=True,
    )

elif page == "Genre Analysis":
    genre_metrics = (
        filtered.groupby("genre", as_index=False)
        .agg(
            average_rating=("imdb_rating", "mean"),
            total_revenue=("worldwide_revenue", "sum"),
            movie_count=("movie_id", "count"),
        )
    )
    st.plotly_chart(
        px.bar(genre_metrics, x="genre", y="average_rating",
               title="Average Rating by Genre"),
        use_container_width=True,
    )
    st.plotly_chart(
        px.bar(genre_metrics, x="genre", y="total_revenue",
               title="Revenue by Genre"),
        use_container_width=True,
    )
    selected_genre = st.selectbox("Drill down to genre", sorted(filtered["genre"].dropna().unique()))
    st.dataframe(filtered[filtered["genre"] == selected_genre].sort_values("worldwide_revenue", ascending=False),
                 use_container_width=True)

elif page == "Director and Production Company Analysis":
    director_metrics = (
        filtered.groupby("director", as_index=False)
        .agg(total_revenue=("worldwide_revenue", "sum"), movie_count=("movie_id", "count"))
        .sort_values("total_revenue", ascending=False)
    )
    company_metrics = (
        filtered.groupby("production_company", as_index=False)
        .agg(total_revenue=("worldwide_revenue", "sum"), movie_count=("movie_id", "count"))
        .sort_values("total_revenue", ascending=False)
    )
    st.plotly_chart(px.bar(director_metrics, x="director", y="total_revenue",
                           title="Director-Wise Revenue"),
                    use_container_width=True)
    st.plotly_chart(px.bar(company_metrics, x="production_company", y="total_revenue",
                           title="Production-Company Revenue"),
                    use_container_width=True)

elif page == "Movie Explorer":
    sorted_movies = filtered.sort_values("worldwide_revenue", ascending=False)
    search = st.text_input("Search by movie title")
    if search:
        sorted_movies = sorted_movies[
            sorted_movies["title"].str.contains(search, case=False, na=False)
        ]
    st.dataframe(sorted_movies, use_container_width=True)
    st.download_button(
        "Download movie results",
        sorted_movies.to_csv(index=False).encode("utf-8"),
        file_name="movie_explorer_results.csv",
        mime="text/csv",
    )

else:
    st.subheader("Data Quality")
    quality = pd.DataFrame({
        "check": [
            "Rows",
            "Duplicate movie IDs",
            "Missing budgets",
            "Missing ratings",
            "Revenue mismatches",
        ],
        "value": [
            len(filtered),
            int(filtered["movie_id"].duplicated().sum()),
            int(filtered["budget"].isna().sum()),
            int(filtered["imdb_rating"].isna().sum()),
            int((filtered["revenue_reconciliation"] == "MISMATCH").sum()),
        ],
    })
    st.dataframe(quality, use_container_width=True)
    st.info("Synthetic source data. Missing and invalid values are retained or flagged according to the cleaning rules.")
