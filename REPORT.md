# Data Engineering Assignment Report

## Project Information
- Student ID: 2026201123
- Domain: Online Courses
- Database: PostgreSQL

## Data Generation
Generated sample CSV datasets for people, items, events and changes
using the provided Python generator.

## Database Design
Implemented a Star Schema consisting of:
- dim_date
- dim_person
- dim_item
- fact_event

Primary keys, foreign keys and check constraints were added.

## Data Loading
Used Python and SQLAlchemy to load dimension and fact data
from CSV files into PostgreSQL.

## SCD Type 2
Implemented historical tracking of person changes using
valid_from, valid_to and is_current fields.

## Analytical Queries
Implemented:
- A: Monthly branch event count and revenue
- B: Monthly top 3 items
- C: Monthly branch growth using LAG
- D: Items never used
- E: SCD Type 2 and SCD Type 1 revenue comparison
- F: EXPLAIN ANALYZE and index performance test

## SQL Injection
Demonstrated an unsafe SQL query and a safe parameterized query.
Unsafe query returned 839 rows, while the safe query returned 0 rows.

## Performance Test
Initial monthly aggregation execution time: 8.502 ms.
After index creation, the same aggregation took 8.610 ms.
The date-range query used Bitmap Index Scan and took 0.865 ms.

## Conclusion
The project demonstrates data generation, dimensional modeling,
ETL loading, historical data tracking, analytical SQL,
query optimization and SQL injection prevention.
