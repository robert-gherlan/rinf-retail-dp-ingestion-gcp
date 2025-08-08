import os
import polars as pl
from google.cloud import storage
from google.cloud.storage import Bucket

GCP_PROJECT = "rinf-retail-dp-discounts"
BUCKET_NAME = "rinf_retail_dp_discounts_ingestion"
BUCKET_LOCATION = "EU"
CSV_FILE_PATH = "input/discounts.csv"
NDJSON_FILE_PATH = "output/discounts.ndjson"


def csv_to_ndjson(csv_file: str) -> str:
    df = pl.read_csv(csv_file)
    df = df.rename(lambda column_name: column_name.replace(' ', '_'))
    df.write_ndjson(NDJSON_FILE_PATH)
    return NDJSON_FILE_PATH


def ndjson_to_cloud_storage(source_file_name: str):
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
    ndjson_file = csv_to_ndjson(csv_file=CSV_FILE_PATH)
    ndjson_to_cloud_storage(source_file_name=ndjson_file)


if __name__ == "__main__":
    main()
