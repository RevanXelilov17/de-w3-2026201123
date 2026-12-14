WITH m AS (
  SELECT f.branch, d.year, d.month, sum(f.amount) AS revenue
  FROM fact_event f
  JOIN dim_date d USING (date_key)
  GROUP BY f.branch, d.year, d.month
)
SELECT *, round(100 * (revenue / NULLIF(LAG(revenue) OVER w, 0) - 1), 2) AS growth_pct
FROM m
WINDOW w AS (PARTITION BY branch ORDER BY year, month)
ORDER BY branch, year, month;
