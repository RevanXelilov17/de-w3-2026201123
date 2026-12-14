WITH m AS (
  SELECT f.branch, d.year, d.month,
         count(*) AS events, sum(f.amount) AS revenue
  FROM fact_event f
  JOIN dim_date d USING (date_key)
  GROUP BY f.branch, d.year, d.month
)
SELECT * FROM m ORDER BY branch, year, month;
