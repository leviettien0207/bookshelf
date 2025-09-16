from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

def _my_python_task():
    """A simple Python function to be called by a PythonOperator."""
    print("Executing Python task: Hello from Airflow!")

with DAG(
    dag_id='example_simple_dag',
    start_date=datetime(2023, 1, 1),
    schedule_interval=timedelta(days=1), # Runs daily
    catchup=False, # Prevents backfilling for past intervals
    tags=['example'],
) as dag:
    # Task 1: A BashOperator to execute a shell command
    start_task = BashOperator(
        task_id='start_greeting',
        bash_command='echo "Starting the DAG..."',
    )

    # Task 2: A PythonOperator to call a Python function
    python_task = PythonOperator(
        task_id='execute_python_logic',
        python_callable=_my_python_task,
    )

    # Task 3: Another BashOperator with a dependency on the Python task
    end_task = BashOperator(
        task_id='finish_greeting',
        bash_command='echo "DAG finished successfully!"',
    )

    # Define task dependencies
    start_task >> python_task >> end_task