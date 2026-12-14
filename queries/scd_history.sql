SELECT * FROM dim_person
WHERE person_id = (SELECT person_id FROM dim_person
                   GROUP BY person_id
                   ORDER BY count(*) DESC, person_id
                   LIMIT 1)
ORDER BY valid_from;
