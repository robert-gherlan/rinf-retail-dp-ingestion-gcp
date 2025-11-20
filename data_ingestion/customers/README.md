# Customers Data Ingestion

## Raw Customers BigQuery Table

```sql
CREATE OR REPLACE EXTERNAL TABLE raw_customers.raw_customers OPTIONS (
  format = 'PARQUET',
  uris = ['gs://rinf_retail_dp_customers_ingestion/customers.parquet']
);
```

## Prep Customers BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-customers.prep_customers.prep_customers` AS (
  SELECT
    Customer_ID AS customer_id,
    Name AS name,
    Email AS email,
    Telephone AS phone,
    City AS city_name,
    Country AS country_name,
    Gender AS gender,
    CAST(Date_Of_Birth AS DATE) AS birth_date,
    COALESCE(Job_Title, 'N/A') AS job_title
  FROM `rinf-retail-dp-customers.raw_customers.raw_customers`
)
```

## Customers BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-customers.customers.customers` AS (
  SELECT
    customer_id,
    name,
    email,
    phone,
    city_name,
    country_name,
    gender,
    birth_date,
    job_title
  FROM `rinf-retail-dp-customers.prep_customers.prep_customers`
)
```

## Grant Access Permissions

```sql
GRANT `roles/bigquery.dataViewer` ON TABLE `rinf-retail-dp-customers.customers.customers` TO "serviceAccount:sa-bigquery@rinf-retail-dp-commons-sales.iam.gserviceaccount.com", "user:gherlanilierobert@gmail.com"
```
