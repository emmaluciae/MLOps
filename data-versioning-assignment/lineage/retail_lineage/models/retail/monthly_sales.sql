
-- Monthly sales report
-- Depends on the cleaned retail staging model

{{ config(materialized='table') }}

SELECT
    invoice_month AS InvoiceMonth,
    ROUND(SUM(revenue), 2) AS TotalRevenue,
    COUNT(DISTINCT invoice_no) AS UniqueInvoices,
    SUM(quantity) AS UnitsSold
FROM {{ ref('stg_retail_sales') }}
GROUP BY invoice_month
ORDER BY invoice_month

