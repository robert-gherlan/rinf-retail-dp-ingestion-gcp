# Transactions Data Ingestion

## Raw Transactions BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-transactions.prep_transactions.prep_transactions_partitioned`
PARTITION BY transaction_date
CLUSTER BY customer_id
OPTIONS (
  require_partition_filter = TRUE
)
AS (
  SELECT
    CAST(transaction_date_time AS DATE) AS transaction_date, *
  FROM `rinf-retail-dp-transactions.prep_transactions.prep_transactions`
);
```

## Prep Transactions BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-transactions.prep_transactions.prep_transactions` AS (
  SELECT
    CAST(Date AS DATETIME) AS transaction_date_time,
    Invoice_ID AS invoice_id,
    Line AS line,
    Customer_ID AS customer_id,
    Product_ID AS product_id,
    COALESCE(Size, 'N/A') AS size,
    COALESCE(Color, 'N/A') AS color,
    Unit_Price AS unit_price,
    Quantity AS quantity,
    Discount AS discount,
    Line_Total AS line_total,
    Store_ID AS store_id,
    Employee_ID AS employee_id,
    Currency AS currency,
    Currency_Symbol AS currency_symbol,
    SKU AS sku,
    Transaction_Type AS transaction_type,
    Payment_Method AS payment_method,
    Invoice_Total AS invoice_total
  FROM `rinf-retail-dp-transactions.raw_transactions.raw_transactions`
)
```

## Transactions BigQuery Table

```sql
CREATE OR REPLACE TABLE `rinf-retail-dp-transactions.transactions.transactions` AS (
  SELECT
    transaction_date_time,
    invoice_id,
    line,
    customer_id,
    product_id,
    size,
    color,
    unit_price,
    quantity,
    discount,
    line_total,
    store_id,
    employee_id,
    currency,
    currency_symbol,
    sku,
    transaction_type,
    payment_method,
    invoice_total
  FROM `rinf-retail-dp-transactions.prep_transactions.prep_transactions`
)
```

## Grant Access Permissions

```sql
GRANT `roles/bigquery.dataViewer` ON TABLE `rinf-retail-dp-transactions.transactions.transactions` TO "serviceAccount:sa-bigquery@rinf-retail-dp-commons-sales.iam.gserviceaccount.com", "user:gherlanilierobert@gmail.com"
```
