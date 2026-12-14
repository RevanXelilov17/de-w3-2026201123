import csv, os
from datetime import date
from sqlalchemy import create_engine, text

engine = create_engine(os.environ["DB_URL"])   # bazaya qosulma

def read(name):                                # CSV faylini oxuyur
    path = f"onlayn_kurs_{name}_2026201123.csv"
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))