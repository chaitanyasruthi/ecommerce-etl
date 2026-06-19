# Ecommerce ETL Pipeline

## Project Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline using Apache Airflow and MySQL.

The pipeline performs:

1. Ingestion of raw order data from CSV files
2. Data validation and transformation
3. Incremental loading into a fact table
4. Workflow orchestration using Airflow
5. Containerized deployment using Docker

---

## Tech Stack

- Python
- Apache Airflow
- MySQL
- Docker
- Pandas
- Git & GitHub

---

## Project Structure

ecommerce-etl/
│
├── dags/
│ └── ecommerce_etl.py
│
├── data/
│ └── raw_orders/
│ └── orders_20230101.csv
│
├── sql/
│ └── create_tables.sql
│
├── tests/
│ ├── test_data_validation.py
│ └── test_transform_logic.py
│
├── requirements.txt
├── docker-compose.yml
└── README.md

---

## ETL Workflow

### Extract
Reads order data from CSV files.

### Transform
- Removes invalid records
- Validates quantity and item price

### Load
Loads validated records into the fact_orders table using incremental loading.

---

## Database Tables

### raw_orders

Stores incoming order records.

### fact_orders

Stores transformed order records for analytics.

### error_records

Stores invalid records detected during validation.

---

## Airflow DAG

Tasks:

1. ingest_raw_data
2. transform_and_validate_data
3. load_fact_data_incrementally

Workflow:

ingest_raw_data
↓
transform_and_validate_data
↓
load_fact_data_incrementally

---

## Results

- Successfully loaded 100 records into raw_orders
- Successfully loaded 100 records into fact_orders
- Airflow DAG execution completed successfully

