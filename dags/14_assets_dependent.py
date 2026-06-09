from airflow.sdk import dag, task, asset
from pendulum import datetime
import os
from asset_13 import fetch_data

@asset(
    schedule=fetch_data,
    # This is optional but good to include for the clarity about asset's location
    uri = '/opt/airflow/logs/data/data_processed.txt',
    name = 'processed_data'
)

def process_data(self):
    
    # Ensure that the directory exists
    os.makedirs(os.path.dirname(self.uri), exist_ok=True)
    
    # Simulate data by writing to a file
    with open(self.uri, 'w') as f:
        f.write(f"Data processed Succesfully\n")
        
    print(f"Data processed to {self.uri}")