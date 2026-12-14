SELECT i.item_id, i.title
FROM dim_item i
WHERE NOT EXISTS (SELECT 1 FROM fact_event f WHERE f.item_sk = i.item_sk);
