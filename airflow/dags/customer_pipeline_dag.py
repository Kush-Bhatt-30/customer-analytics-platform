"""Airflow DAG placeholder for customer pipeline
"""
from datetime import datetime

try:
    from airflow import DAG
    from airflow.operators.python import PythonOperator
except Exception:
    DAG = object
    PythonOperator = None


def dummy_task():
    print("run pipeline step")

with (DAG("customer_pipeline", start_date=datetime(2025,1,1), schedule_interval="@daily", catchup=False)
      if DAG is not object else None) as dag:
    if PythonOperator:
        t1 = PythonOperator(task_id="step1", python_callable=dummy_task)

