
-- Product performance report
-- Excludes known service codes from merchandise rankings

{{ config(materialized='table') }}

SELECT
    stock_code AS StockCode,
    description AS Description,
    ROUND(SUM(revenue), 2) AS TotalRevenue,
    SUM(quantity) AS UnitsSold,
    COUNT(DISTINCT invoice_no) AS UniqueInvoices
FROM {{ ref('stg_retail_sales') }}
WHERE stock_code NOT IN ('DOT', 'POST', 'M')
GROUP BY stock_code, description
ORDER BY TotalRevenue DESC

