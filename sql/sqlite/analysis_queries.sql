-- 1. Top 10 movies by worldwide revenue
SELECT title, worldwide_revenue
FROM movie_performance
WHERE worldwide_revenue IS NOT NULL
ORDER BY worldwide_revenue DESC
LIMIT 10;

-- 2. Top 10 rated movies with at least 100,000 votes
SELECT title, imdb_rating, vote_count
FROM movie_performance
WHERE imdb_rating IS NOT NULL AND vote_count >= 100000
ORDER BY imdb_rating DESC, vote_count DESC
LIMIT 10;

-- 3. Genre-wise average rating
SELECT genre_name, ROUND(AVG(imdb_rating), 2) AS average_rating
FROM movie_performance
WHERE imdb_rating IS NOT NULL
GROUP BY genre_name
HAVING COUNT(*) >= 20
ORDER BY average_rating DESC;

-- 4. Genre-wise total worldwide revenue
SELECT genre_name, ROUND(SUM(worldwide_revenue), 2) AS total_revenue
FROM movie_performance
WHERE worldwide_revenue IS NOT NULL
GROUP BY genre_name
HAVING COUNT(*) >= 20
ORDER BY total_revenue DESC;

-- 5. Year-wise releases and collections
SELECT release_year, COUNT(*) AS movie_count,
       ROUND(SUM(worldwide_revenue), 2) AS total_revenue
FROM movie_performance
WHERE release_year <> 1900
GROUP BY release_year
ORDER BY release_year;

-- 6. Highest-grossing directors
SELECT director_name, ROUND(SUM(worldwide_revenue), 2) AS total_revenue
FROM movie_performance
WHERE worldwide_revenue IS NOT NULL
GROUP BY director_name
ORDER BY total_revenue DESC;

-- 7. Production-company performance
SELECT company_name, COUNT(*) AS movie_count,
       ROUND(SUM(worldwide_revenue), 2) AS total_revenue
FROM movie_performance
WHERE worldwide_revenue IS NOT NULL
GROUP BY company_name
ORDER BY total_revenue DESC;

-- 8. Budget versus worldwide revenue
SELECT ROUND(AVG(budget), 2) AS average_budget,
       ROUND(AVG(worldwide_revenue), 2) AS average_worldwide_revenue
FROM movie_performance
WHERE budget IS NOT NULL AND worldwide_revenue IS NOT NULL;

-- 9. Most profitable movies
SELECT title, profit, roi_pct
FROM movie_performance
WHERE profit IS NOT NULL
ORDER BY profit DESC
LIMIT 10;

-- 10. High-rated movies with comparatively low worldwide revenue
WITH thresholds AS (
    SELECT AVG(imdb_rating) AS avg_rating,
           AVG(worldwide_revenue) AS avg_revenue
    FROM movie_performance
    WHERE imdb_rating IS NOT NULL AND worldwide_revenue IS NOT NULL
)
SELECT m.title, m.imdb_rating, m.worldwide_revenue
FROM movie_performance m, thresholds t
WHERE m.imdb_rating >= t.avg_rating
  AND m.worldwide_revenue < t.avg_revenue
ORDER BY m.imdb_rating DESC
LIMIT 10;

-- 11. Rank movies by genre using a window function
SELECT title, genre_name, worldwide_revenue,
       RANK() OVER (PARTITION BY genre_name ORDER BY worldwide_revenue DESC) AS genre_rank
FROM movie_performance
WHERE worldwide_revenue IS NOT NULL;

-- 12. Year-wise revenue change using LAG
WITH yearly AS (
    SELECT release_year, SUM(worldwide_revenue) AS revenue
    FROM movie_performance
    WHERE release_year <> 1900 AND worldwide_revenue IS NOT NULL
    GROUP BY release_year
)
SELECT release_year, revenue,
       LAG(revenue) OVER (ORDER BY release_year) AS previous_revenue
FROM yearly;
