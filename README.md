\# Data Engineering Assignment – Online Courses



\## Project Information

\- Student ID: 2026201123

\- Domain: Online Courses

\- Database: PostgreSQL



\## Project Overview

This project implements a Data Engineering solution for an online courses platform.



The project includes:

\- Synthetic data generation using Python.

\- Star Schema database design.

\- ETL data loading using Python and SQLAlchemy.

\- Slowly Changing Dimension (SCD) Type 2.

\- Analytical SQL queries.

\- SQL injection demonstration and prevention.

\- Query performance analysis using EXPLAIN ANALYZE.



\## Database Design

The Star Schema consists of:



\- `dim\_date`

\- `dim\_person`

\- `dim\_item`

\- `fact\_event`



The fact table stores events and references the dimension tables through foreign keys.



\## Project Structure



\- `gen\_w3.py` – Generates sample CSV datasets.

\- `schema.sql` – Creates database tables.

\- `common.py` – Shared database connection and CSV functions.

\- `load\_dims.py` – Loads dimension data.

\- `scd.py` – Implements SCD Type 2.

\- `load\_fact.py` – Loads fact data.

\- `sql\_injection\_demo.py` – Demonstrates SQL injection.

\- `queries/` – Contains analytical SQL queries.

\- `screenshots/` – Contains project evidence.

\- `REPORT.md` – Project report.

\- `DECISIONS.md` – Technical decisions.

\- `AI\_USAGE.md` – AI usage disclosure.



\## Requirements

\- Python 3

\- PostgreSQL

\- SQLAlchemy

\- psycopg



\## Execution



1\. Generate datasets:

&#x20;  `python gen\_w3.py 2026201123`



2\. Configure the database connection using the `DB\_URL` environment variable.



3\. Create database tables using `schema.sql`.



4\. Load dimensions:

&#x20;  `python load\_dims.py`



5\. Apply SCD Type 2:

&#x20;  `python scd.py`



6\. Load fact data:

&#x20;  `python load\_fact.py`



\## Analytical Queries



\- A: Monthly event count and revenue by branch.

\- B: Monthly top 3 items using RANK().

\- C: Monthly branch revenue growth using LAG().

\- D: Items that have never been used.

\- E: SCD Type 2 and SCD Type 1 revenue comparison.

\- F: Query execution plan and index performance analysis.



\## SQL Injection

Run the demonstration:



`python sql\_injection\_demo.py`



The project compares an unsafe SQL query with a safe parameterized query.



\## Documentation

\- \[Project Report](REPORT.md)

\- \[Technical Decisions](DECISIONS.md)

\- \[AI Usage Disclosure](AI\_USAGE.md)

