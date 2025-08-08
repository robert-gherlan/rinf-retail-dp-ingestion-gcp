import os
import polars as pl
from google.cloud import storage
from google.cloud.storage import Bucket

GCP_PROJECT = "rinf-retail-dp-transactions"
BUCKET_NAME = "rinf_retail_dp_transactions_ingestion"
BUCKET_LOCATION = "EU"
CSV_FILE_PATH = "input/transactions.csv"
PARQUET_FILE_PATH = "output/transactions.parquet"


def csv_to_parquet(csv_file: str) -> str:
    pl.scan_csv(csv_file).sink_parquet(
        PARQUET_FILE_PATH, row_group_size=100_000)
    return PARQUET_FILE_PATH


def parquet_to_cloud_storage(source_file_name: str):
    storage_client = storage.Client(project=GCP_PROJECT)
    bucket = Bucket(storage_client, BUCKET_NAME)
    if not bucket.exists():
        bucket = storage_client.create_bucket(
            bucket_or_name=BUCKET_NAME, location=BUCKET_LOCATION, project=GCP_PROJECT, enable_object_retention=True)
    destination_blob_name = os.path.basename(source_file_name)
    blob = bucket.blob(destination_blob_name)
    blob.upload_from_filename(source_file_name)
    print(f"File {source_file_name} uploaded to {destination_blob_name}.")


def main():
    parquet_file = csv_to_parquet(csv_file=CSV_FILE_PATH)
    parquet_to_cloud_storage(source_file_name=parquet_file)


if __name__ == "__main__":
    main()
