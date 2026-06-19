from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.mysql.hooks.mysql import MySqlHook
from datetime import datetime
import pandas as pd


def ingest_raw_data():

    csv_file = "/opt/airflow/data/raw_orders/orders_20230101.csv"

    df = pd.read_csv(csv_file)

    mysql_hook = MySqlHook(
        mysql_conn_id="mysql_ecommerce_data"
    )

    conn = mysql_hook.get_conn()
    cursor = conn.cursor()

    for _, row in df.iterrows():

        cursor.execute("""
        INSERT IGNORE INTO raw_orders
        (
            order_id,
            customer_id,
            product_name,
            item_price,
            quantity,
            order_date
        )
        VALUES (%s,%s,%s,%s,%s,%s)
        """,
        (
            row["order_id"],
            row["customer_id"],
            row["product_name"],
            row["item_price"],
            row["quantity"],
            row["order_date"]
        ))

    conn.commit()

    cursor.close()
    conn.close()

    print("Data loaded into raw_orders")


def transform_and_validate_data():

    mysql_hook = MySqlHook(
        mysql_conn_id="mysql_ecommerce_data"
    )

    conn = mysql_hook.get_conn()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM raw_orders
    WHERE quantity <= 0
       OR item_price <= 0
    """)

    conn.commit()

    print("Validation completed")

    cursor.close()
    conn.close()


def load_fact_data_incrementally():

    mysql_hook = MySqlHook(
        mysql_conn_id="mysql_ecommerce_data"
    )

    conn = mysql_hook.get_conn()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO fact_orders
    (
        order_id,
        customer_id,
        product_name,
        total_order_value,
        order_date,
        processed_timestamp
    )
    SELECT
        order_id,
        customer_id,
        product_name,
        (item_price * quantity) AS total_order_value,
        order_date,
        NOW()
    FROM raw_orders
    WHERE order_id NOT IN (
        SELECT order_id
        FROM fact_orders
    )
    """)

    conn.commit()

    print("Data loaded into fact_orders")

    cursor.close()
    conn.close()


with DAG(
    dag_id="ecommerce_etl",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:

    ingest = PythonOperator(
        task_id="ingest_raw_data",
        python_callable=ingest_raw_data
    )

    transform = PythonOperator(
        task_id="transform_and_validate_data",
        python_callable=transform_and_validate_data
    )

    load = PythonOperator(
        task_id="load_fact_data_incrementally",
        python_callable=load_fact_data_incrementally
    )

    ingest >> transform >> load