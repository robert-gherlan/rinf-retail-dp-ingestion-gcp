# Employees Data Ingestion

## Raw Employees BigQuery Table

## Prep Employees BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-employees.prep_employees.prep_employees` AS (
  SELECT
    `Employee ID` AS employee_id,
    `Store ID` AS store_id,
    COALESCE(Name, 'N/A') AS name,
    COALESCE(Position, 'N/A') AS position
  FROM `rinf-retail-dp-employees.ingestion.raw_employees`
)
```

## Employees BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-employees.employees.employees` AS (
  SELECT
    employee_id,
    store_id,
    name,
    position
  FROM `rinf-retail-dp-employees.prep_employees.prep_employees`
)
```

## Grant Access Permissions

```sql
GRANT `roles/bigquery.dataViewer` ON TABLE `rinf-retail-dp-employees.employees.employees` TO "serviceAccount:sa-bigquery@rinf-retail-dp-commons-sales.iam.gserviceaccount.com", "user:gherlanilierobert@gmail.com"
```
