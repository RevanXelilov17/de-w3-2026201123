-- F: EXPLAIN ANALYZE performance comparison

-- Before index (recorded before index creation):
-- Monthly aggregation execution time: 8.502 ms
-- Plan used Seq Scan on fact_event.

-- Create index:
CREATE INDEX IF NOT EXISTS idx_fact_event_date_key
ON fact_event(date_key);

-- After index: selective date range query
EXPLAIN (ANALYZE, BUFFERS)
SELECT *
FROM fact_event
WHERE date_key BETWEEN 20260101 AND 20260131;
