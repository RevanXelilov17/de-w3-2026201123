WITH scd2 AS (
  SELECT p.branch, sum(f.amount) AS rev
  FROM fact_event f JOIN dim_person p USING (person_sk)
  GROUP BY p.branch
), scd1 AS (
  SELECT cur.branch, sum(f.amount) AS rev
  FROM fact_event f
  JOIN dim_person p USING (person_sk)
  JOIN dim_person cur ON cur.person_id = p.person_id AND cur.is_current
  GROUP BY cur.branch
)
SELECT branch, scd2.rev AS scd2_rev, scd1.rev AS scd1_rev,
       scd1.rev - scd2.rev AS diff
FROM scd2 JOIN scd1 USING (branch)
ORDER BY branch;
