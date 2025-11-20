import pandas as pd
import pandas_gbq
from google.cloud import bigquery
from google.api_core.exceptions import NotFound

GCP_PROJECT = "rinf-retail-dp-employees"
BIGQUERY_DATASET_ID = "ingestion"
BIGQUERY_LOCATION = "EU"
BIGQUERY_TABLE_ID = f"{GCP_PROJECT}.{BIGQUERY_DATASET_ID}.raw_employees"
CSV_FILE_PATH = "input/employees.csv"


def create_dataset_if_not_exists(project_id, dataset_id, location="EU"):
    client = bigquery.Client(project=project_id)
    dataset_ref = client.dataset(dataset_id)

    try:
        client.get_dataset(dataset_ref)  # Check if dataset exists
        print(f"Dataset '{dataset_id}' already exists.")
    except NotFound:
        dataset = bigquery.Dataset(dataset_ref)
        dataset.location = location
        dataset = client.create_dataset(dataset)
        print(f"Dataset '{dataset_id}' created in location '{location}'.")


def main():
    df = pd.read_csv(CSV_FILE_PATH)
    create_dataset_if_not_exists(
        project_id=GCP_PROJECT, dataset_id=BIGQUERY_DATASET_ID, location=BIGQUERY_LOCATION)
    pandas_gbq.to_gbq(df, BIGQUERY_TABLE_ID,
                      project_id=GCP_PROJECT, if_exists='replace')


if __name__ == "__main__":
    main()
