# Discounts Data Ingestion

## Raw Discounts BigQuery Table

```sql
CREATE OR REPLACE EXTERNAL TABLE `rinf-retail-dp-discounts.raw_discounts.raw_discounts` OPTIONS (
  format = 'JSON',
  uris = ['gs://rinf_retail_dp_discounts_ingestion/discounts.ndjson']
);
```

## Prep Discounts BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-discounts.prep_discounts.prep_discounts` AS (
  SELECT
    CAST(Start AS DATE) AS start_date,
    CAST(`End` AS DATE) AS end_date,
    Discont AS discount,
    Description AS description,
    COALESCE(Category, 'N/A') AS category,
    COALESCE(Sub_Category, 'N/A') AS sub_category
  FROM `rinf-retail-dp-discounts.raw_discounts.raw_discounts`
)
```

## Discounts BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-discounts.discounts.discounts` AS (
  SELECT
    start_date,
    end_date,
    discount,
    description,
    category,
    sub_category
  FROM `rinf-retail-dp-discounts.prep_discounts.prep_discounts`
)
```

## Grant Access Permissions

```sql
GRANT `roles/bigquery.dataViewer` ON TABLE `rinf-retail-dp-discounts.discounts.discounts` TO "serviceAccount:sa-bigquery@rinf-retail-dp-commons-sales.iam.gserviceaccount.com", "user:gherlanilierobert@gmail.com"
```
