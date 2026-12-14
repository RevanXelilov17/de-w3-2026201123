from common import *

events = read("events")
days = [date.fromisoformat(e["event_date"]) for e in events]

with engine.begin() as c:   # xeta olsa, hec ne yazilmir
    # dim_date: ilk tarixden son tarixe qeder her gun
    c.execute(text("""
        INSERT INTO dim_date
        SELECT CAST(to_char(d, 'YYYYMMDD') AS int), CAST(d AS date),
               EXTRACT(YEAR FROM d), EXTRACT(MONTH FROM d)
        FROM generate_series(CAST(:s AS date), CAST(:e AS date),
                             interval '1 day') AS d
    """), {"s": min(days), "e": max(days)})

    # telebeler: ilk versiya
    c.execute(text("""INSERT INTO dim_person
        (person_id, name, branch, plan, valid_from, valid_to, is_current)
        VALUES (:person_id, :name, :branch, :plan,
                '1900-01-01', '9999-12-31', true)"""),
        [{**p, "person_id": int(p["person_id"])} for p in read("people")])

    # kurslar
    c.execute(text("""INSERT INTO dim_item (item_id, title, category, price)
        VALUES (:item_id, :title, :category, :price)"""),
        [{**i, "item_id": int(i["item_id"]), "price": float(i["price"])}
         for i in read("items")])

    for t in ("dim_date", "dim_person", "dim_item"):
        print(t, c.execute(text(f"SELECT count(*) FROM {t}")).scalar())