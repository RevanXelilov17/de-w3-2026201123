from common import *

rows = []
for e in read("events"):
    d = date.fromisoformat(e["event_date"])
    rows.append({"eid": int(e["event_id"]), "key": int(d.strftime("%Y%m%d")),
                 "pid": int(e["person_id"]), "iid": int(e["item_id"]),
                 "branch": e["branch"], "q": int(e["quantity"]), "d": d})

with engine.begin() as c:
    c.execute(text("""INSERT INTO fact_event
        (event_id, date_key, person_sk, item_sk, branch, quantity, unit_price)
        SELECT :eid, :key, p.person_sk, i.item_sk, :branch, :q, i.price
        FROM dim_person p, dim_item i
        WHERE p.person_id = :pid AND i.item_id = :iid
          AND :d >= p.valid_from AND :d < p.valid_to"""), rows)
    print("fact_event:", c.execute(text("SELECT count(*) FROM fact_event")).scalar())