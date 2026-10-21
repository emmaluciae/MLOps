
-- Geographic sales performance report
-- Calculates revenue and revenue share by country

{{ config(materialized='table') }}

WITH country_totals AS (
    SELECT
        country AS Country,
        ROUND(SUM(revenue), 2) AS TotalRevenue,
        COUNT(DISTINCT invoice_no) AS UniqueInvoices,
        SUM(quantity) AS UnitsSold
    FROM {{ ref('stg_retail_sales') }}
    GROUP BY country
)

SELECT
    Country,
    TotalRevenue,
    UniqueInvoices,
    UnitsSold,
    ROUND(
        100.0 * TotalRevenue / SUM(TotalRevenue) OVER (),
        2
    ) AS RevenueSharePct
FROM country_totals
ORDER BY TotalRevenue DESC

