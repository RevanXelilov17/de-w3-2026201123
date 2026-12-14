WITH r AS (
  SELECT d.year, d.month, i.title, count(*) AS n,
         RANK() OVER (PARTITION BY d.year, d.month ORDER BY count(*) DESC) AS rnk
  FROM fact_event f
  JOIN dim_date d USING (date_key)
  JOIN dim_item i USING (item_sk)
  GROUP BY d.year, d.month, i.item_sk, i.title
)
SELECT * FROM r WHERE rnk <= 3 ORDER BY year, month, rnk;
