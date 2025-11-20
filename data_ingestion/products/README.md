# Products Data Ingestion

## Raw Products BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-products.ingestion.raw_products` (
  subscription_name STRING,
  message_id STRING,
  publish_time TIMESTAMP,
  data STRING,
  attributes STRING
)
```

## Prep Products BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-products.prep_products.prep_products` AS (
  SELECT
    message_id,
    subscription_name,
    publish_time,
    PARSE_JSON(attributes) AS attributes,
    PARSE_JSON(SAFE_CONVERT_BYTES_TO_STRING(data)) AS data
  FROM `rinf-retail-dp-products.ingestion.raw_products`
)
```

## Products BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-products.products.products` AS (
  SELECT
    message_id,
    publish_time,
    CAST(JSON_VALUE(data, '$.Product ID') AS INT64) AS product_id,
    JSON_VALUE(data, '$.Category') AS category,
    JSON_VALUE(data, '$.Sub Category') AS sub_category,
    JSON_VALUE(data, '$.Description PT') AS description_pt,
    JSON_VALUE(data, '$.Description DE') AS description_de,
    JSON_VALUE(data, '$.Description FR') AS description_fr,
    JSON_VALUE(data, '$.Description ES') AS description_es,
    JSON_VALUE(data, '$.Description ZH') AS description_zh,
    COALESCE(NULLIF(TRIM(JSON_VALUE(data, '$.Color')), ''), 'N/A') AS color,
    SPLIT(NULLIF(TRIM(JSON_VALUE(data, '$.Sizes')), ''), '|') AS sizes,
    PARSE_NUMERIC(JSON_VALUE(data, '$.Production Cost')) AS production_cost
  FROM `rinf-retail-dp-products.prep_products.prep_products`
)
```

## Grant Access Permissions

```sql
GRANT `roles/bigquery.dataViewer` ON TABLE `rinf-retail-dp-products.products.products` TO "serviceAccount:sa-bigquery@rinf-retail-dp-commons-sales.iam.gserviceaccount.com", "user:gherlanilierobert@gmail.com"
```
