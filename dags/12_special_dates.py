from airflow.sdk import dag, task
from pendulum import datetime
from airflow.timetables.events import EventsTimetable

special_dates = EventsTimetable(
    event_dates=[
        datetime(2026,1,1),
        datetime(2026,1,15),
        datetime(2026,1,26)
    ]
)

@dag(
    schedule=special_dates,
    start_date = datetime(2026,1,1,tz='America/Halifax'),
    end_date = datetime(2026,1,31,tz='America/Halifax'),
    catchup=True
)

def special_dates_dag():
    
    @task.python
    def special_event_task(**kwargs):
        execution_date = kwargs['logical_date']
        print(f"Running task from special event on {execution_date}")
        
    special_event = special_event_task()
    
#Initialize the DAG
special_dates_dag()