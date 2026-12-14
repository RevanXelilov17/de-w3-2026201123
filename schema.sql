DROP TABLE IF EXISTS fact_event, dim_person, dim_item, dim_date;

-- Ne vaxt
CREATE TABLE dim_date (
  date_key int PRIMARY KEY,
  full_date date NOT NULL UNIQUE,
  year int NOT NULL,
  month int NOT NULL CHECK (month BETWEEN 1 AND 12)
);

-- Kim (SCD 2)
CREATE TABLE dim_person (
  person_sk int GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  person_id int NOT NULL,
  name text NOT NULL,
  branch text NOT NULL,
  plan text NOT NULL CHECK (plan IN ('standart', 'premium')),
  valid_from date NOT NULL,
  valid_to date NOT NULL,
  is_current boolean NOT NULL,
  CHECK (valid_from < valid_to)
);

-- Ne
CREATE TABLE dim_item (
  item_sk int GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  item_id int NOT NULL UNIQUE,
  title text NOT NULL,
  category text NOT NULL,
  price numeric(10,2) NOT NULL CHECK (price > 0)
);

-- Hadise
CREATE TABLE fact_event (
  event_id int PRIMARY KEY,
  date_key int NOT NULL REFERENCES dim_date,
  person_sk int NOT NULL REFERENCES dim_person,
  item_sk int NOT NULL REFERENCES dim_item,
  branch text NOT NULL,
  quantity int NOT NULL CHECK (quantity > 0),
  unit_price numeric(10,2) NOT NULL,
  amount numeric(12,2) GENERATED ALWAYS AS (quantity * unit_price) STORED
);