from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

def hello_airflow():
    print("Hello, Airflow from HulkEyes - 2 ")

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'hello_airflow_dag',
    default_args=default_args,
    description='A simple hello world DAG',
    schedule_interval='@daily',
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=['example'],
) as dag:
    
    task_hello = PythonOperator(
        task_id='say_hello',
        python_callable=hello_airflow,
    )

    task_hello
