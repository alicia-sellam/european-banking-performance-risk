-- Load data/bank_kpis.csv into bank_kpis.
-- SQL standard / PostgreSQL-compatible. NULL means not verified / not disclosed in this extract.

-- 1. Coverage by bank and metric
SELECT bank, COUNT(*) AS years_in_extract,
       COUNT(revenue_eur_m) AS revenue_years,
       COUNT(net_income_group_share_eur_m) AS net_income_years,
       COUNT(cet1_pct) AS cet1_years,
       COUNT(cost_income_pct) AS cost_income_years,
       COUNT(rote_pct) AS rote_years
FROM bank_kpis GROUP BY bank ORDER BY bank;

-- 2. Revenue growth within each bank; interpret only where consecutive values exist
WITH x AS (
 SELECT bank, year, revenue_eur_m,
        LAG(revenue_eur_m) OVER (PARTITION BY bank ORDER BY year) AS prior_revenue
 FROM bank_kpis
)
SELECT bank, year, revenue_eur_m, prior_revenue,
       CASE WHEN prior_revenue IS NOT NULL AND prior_revenue <> 0
            THEN ROUND(100.0*(revenue_eur_m/prior_revenue-1),2) END AS growth_pct
FROM x ORDER BY bank, year;

-- 3. CET1 and profitability dashboard observations
SELECT bank, year, cet1_pct, cost_income_pct, rote_pct
FROM bank_kpis ORDER BY year, bank;

-- 4. Audit missing values and source notes
SELECT bank, year, source_document, data_notes
FROM bank_kpis
WHERE revenue_eur_m IS NULL OR net_income_group_share_eur_m IS NULL
   OR cet1_pct IS NULL OR cost_income_pct IS NULL OR rote_pct IS NULL
ORDER BY bank, year;
