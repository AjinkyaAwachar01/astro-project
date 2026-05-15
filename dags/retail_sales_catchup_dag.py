from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "data_engineering",
    "retries": 2,
    "retry_delay": timedelta(minutes=2)
}

def process_sales():
    print("Processing historical retail sales data")

with DAG(
    dag_id="retail_sales_catchup_dag",
    default_args=default_args,
    description="Retail sales processing with catchup enabled",
    start_date=datetime(2026, 5, 1),
    schedule="@daily",
    catchup=True,
    tags=["retail", "sales", "catchup"]
) as dag:

    sales_task = PythonOperator(
        task_id="process_sales",
        python_callable=process_sales
    )
