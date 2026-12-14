# Data Engineering Assignment Report

## 1. Project Information

- Student ID: 2026201123
- Domain: Online Courses
- Database: PostgreSQL

## 2. Data Generation

Generated sample CSV datasets for people, items, events and changes using the provided Python generator.

## 3. Database Design

Implemented a Star Schema consisting of:

- `dim_date`
- `dim_person`
- `dim_item`
- `fact_event`

Primary keys, foreign keys and check constraints were added to maintain data integrity.

## 4. Data Loading

Used Python and SQLAlchemy to load dimension and fact data from CSV files into PostgreSQL.

## 5. SCD Type 2

Implemented historical tracking of person changes using `valid_from`, `valid_to` and `is_current` fields. This allows the database to preserve previous versions of student information.

## 6. Analytical Queries

Implemented the following analytical queries:

- A: Monthly event count and revenue by branch using CTE.
- B: Monthly top 3 items based on event count using `RANK()`.
- C: Monthly branch revenue growth using `LAG()`.
- D: Items that have never been used using `NOT EXISTS`.
- E: Revenue comparison between SCD Type 2 historical data and SCD Type 1 current grouping.
- F: Query execution plan analysis using `EXPLAIN ANALYZE` and index testing.

## 7. SQL Injection

Demonstrated an unsafe SQL query and a safe parameterized query using SQLAlchemy.

The unsafe query returned 839 rows, while the safe parameterized query returned 0 rows for the same input.

## 8. Performance Test

The monthly aggregation took 8.502 ms before index creation and 8.610 ms after index creation. PostgreSQL continued to use Seq Scan because the query reads all fact rows.

A separate selective date-range query used Bitmap Index Scan after index creation and took 0.865 ms. No pre-index timing was recorded for this selective query, so this result is not presented as a before-and-after comparison.

## 9. Conclusion

The project demonstrates data generation, dimensional modeling, ETL data loading, historical data tracking with SCD Type 2, analytical SQL queries, query execution plan analysis and SQL injection prevention.