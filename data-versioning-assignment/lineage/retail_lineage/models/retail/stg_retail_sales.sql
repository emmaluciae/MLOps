
-- Staging model for cleaned retail transactions
-- Source: reporting_data/processed/retail_sales_clean.csv

{{ config(materialized='view') }}

SELECT
    CAST(InvoiceNo AS VARCHAR) AS invoice_no,
    CAST(StockCode AS VARCHAR) AS stock_code,
    CAST(Description AS VARCHAR) AS description,
    CAST(Quantity AS INTEGER) AS quantity,
    CAST(InvoiceDate AS TIMESTAMP) AS invoice_date,
    CAST(UnitPrice AS DOUBLE) AS unit_price,
    CAST(CustomerID AS DOUBLE) AS customer_id,
    CAST(Country AS VARCHAR) AS country,
    CAST(Revenue AS DOUBLE) AS revenue,
    CAST(InvoiceMonth AS VARCHAR) AS invoice_month


FROM {{ source('retail_data', 'retail_sales_clean') }}



