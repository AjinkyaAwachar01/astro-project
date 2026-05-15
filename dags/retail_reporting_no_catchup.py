from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "platform_team",
    "retries": 1,
    "retry_delay": timedelta(minutes=1)
}

def generate_report():
    print("Generating retail reporting workflow")

with DAG(
    dag_id="retail_reporting_no_catchup",
    default_args=default_args,
    description="Retail reporting DAG with catchup disabled",
    start_date=datetime(2026, 5, 1),
    schedule="@daily",
    catchup=False,
    tags=["retail", "reporting"]
) as dag:

    report_task = PythonOperator(
        task_id="generate_report",
        python_callable=generate_report
    )
