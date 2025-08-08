# Data Ingestion

This directory contains the data extracted from the following [Kaggle dataset](https://www.kaggle.com/datasets/ricgomes/global-fashion-retail-stores-dataset) which is ingested in GCP in different GCP projects according to the data domain they belong to such as:

- Customers
- Discounts
- Employees
- Products
- Stores
- Transactions

## Install the dependencies

```shell
pip install --upgrade -r requirements.txt
```

## Ingest Customers data

```shell
cd customers
python customers_parquet_data_to_gcs.py
```

## Ingest Discounts data

```shell
cd discounts
python discounts_ndjson_data_to_gcs.py
```

## Ingest Employees data

```shell
cd employees
python employees_csv_data_to_bigquery.py
```

## Ingest Products data

```shell
cd products
python products_json_data_to_pubsub.py
```

## Ingest Stores data

```shell
cd stores
python stores_csv_data_to_bigquery.py
```

## Ingest Transactions data

```shell
cd transactions
python transactions_parquet_data_to_gcs.py
```
