# Stores Data Ingestion

## Prep Stores BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-stores.prep_stores.prep_stores` AS (
  SELECT
    `Store ID` AS store_id,
    Country AS country_name,
    City AS city_name,
    `Store Name` AS store_name,
    `Number of Employees` AS number_of_employees,
    `ZIP Code` AS zip_code,
    Latitude AS latitude,
    Longitude AS longitude
  FROM `rinf-retail-dp-stores.ingestion.raw_stores`
)
```

## Stores BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-stores.stores.stores` AS (
  SELECT
    store_id,
    country_name,
    store_name,
    number_of_employees,
    zip_code,
    ST_GEOGPOINT(longitude, latitude) AS gps_coordinates
  FROM `rinf-retail-dp-stores.prep_stores.prep_stores`
)
```

## Grant Access Permissions

```sql
GRANT `roles/bigquery.dataViewer` ON TABLE `rinf-retail-dp-stores.stores.stores` TO "serviceAccount:sa-bigquery@rinf-retail-dp-commons-sales.iam.gserviceaccount.com", "user:gherlanilierobert@gmail.com"
```
