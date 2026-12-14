from common import *

with engine.begin() as c:
    # deyisiklikleri tarix sirasi ile tetbiq edirik
    for ch in sorted(read("changes"), key=lambda x: x["changed_at"]):
        p = {"pid": int(ch["person_id"]), "branch": ch["new_branch"],
             "plan": ch["new_plan"], "d": date.fromisoformat(ch["changed_at"])}

        # telebenin indiki versiyasi
        cur = c.execute(text("""SELECT person_sk, name, branch, plan, valid_from
            FROM dim_person WHERE person_id = :pid AND is_current"""), p).one()
        if (cur.branch, cur.plan) == (p["branch"], p["plan"]):
            continue   # hec ne deyismeyib

        p.update(sk=cur.person_sk, name=cur.name)
        if cur.valid_from == p["d"]:   # eyni gunde ikinci deyisiklik
            c.execute(text("""UPDATE dim_person
                SET branch = :branch, plan = :plan WHERE person_sk = :sk"""), p)
            continue

        # kohneni bagla
        c.execute(text("""UPDATE dim_person
            SET valid_to = :d, is_current = false WHERE person_sk = :sk"""), p)
        # yenisini ac
        c.execute(text("""INSERT INTO dim_person
            (person_id, name, branch, plan, valid_from, valid_to, is_current)
            VALUES (:pid, :name, :branch, :plan, :d, '9999-12-31', true)"""), p)

    print("dim_person:", c.execute(text("SELECT count(*) FROM dim_person")).scalar())