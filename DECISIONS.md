# Technical Decisions

## 1. Star Schema
A star schema was selected to organize the online course data.
The fact_event table stores events, while dim_date, dim_person
and dim_item store descriptive information.

## 2. SCD Type 2
SCD Type 2 was selected for dim_person to preserve historical
changes in student information, including branch and plan.
The valid_from, valid_to and is_current columns track versions.

## 3. PostgreSQL
PostgreSQL was selected as the relational database.
Constraints and foreign keys maintain data integrity.

## 4. Generated Revenue
The amount column in fact_event is generated as quantity * unit_price
to keep revenue calculations consistent.

## 5. Parameterized SQL
Parameterized queries were used to prevent SQL injection.
The unsafe and safe approaches were demonstrated in sql_injection_demo.py.
