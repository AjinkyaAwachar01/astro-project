from airflow import DAG
from airflow.operators.empty import EmptyOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "platform_engineering",
    "depends_on_past": False,
    "email_on_failure": False,
    "retries": 3,
    "retry_delay": timedelta(minutes=5)
}

with DAG(
    dag_id="gov_retail_pipeline_v1",
    default_args=default_args,
    description="Governance compliant retail DAG",
    start_date=datetime(2026, 5, 1),
    schedule="@daily",
    catchup=False,
    tags=["governance", "retail", "production"]
) as dag:

    start = EmptyOperator(task_id="start")
    end = EmptyOperator(task_id="end")

    start >> end
