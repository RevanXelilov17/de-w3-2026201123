from common import engine
from sqlalchemy import text

# Test ucun zererli olmayan SQL Injection payload
user_input = "' OR '1'='1' --"

with engine.connect() as conn:

    # UNSAFE: istifadeci melumati SQL-e birbasa elave olunur
    unsafe_query = f"""
        SELECT person_id, name, branch
        FROM dim_person
        WHERE name = '{user_input}'
    """

    unsafe_result = conn.execute(text(unsafe_query)).fetchall()

    # SAFE: parametrli SQL sorgusu
    safe_query = text("""
        SELECT person_id, name, branch
        FROM dim_person
        WHERE name = :name
    """)

    safe_result = conn.execute(
        safe_query,
        {"name": user_input}
    ).fetchall()

    print("SQL INJECTION DEMO")
    print("------------------")
    print("User input:", user_input)
    print("Unsafe query result:", len(unsafe_result))
    print("Safe query result:", len(safe_result))

    print("\nUnsafe query ilk 5 netice:")
    for row in unsafe_result[:5]:
        print(row)

    print("\nSafe query neticesi:")
    print(safe_result)
