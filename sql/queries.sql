-- 1
SELECT * FROM fact_aum
ORDER BY aum_crore DESC
LIMIT 5;

-- 2
SELECT AVG(nav)
FROM fact_nav;

-- 3
SELECT state, COUNT(*)
FROM fact_transactions
GROUP BY state;

-- 4
SELECT *
FROM fact_performance
WHERE expense_ratio_pct < 1;

-- 5
SELECT category,
AVG(return_1yr_pct)
FROM fact_performance
GROUP BY category;

-- 6
SELECT fund_house,
SUM(aum_crore)
FROM fact_aum
GROUP BY fund_house;

-- 7
SELECT risk_grade,
COUNT(*)
FROM fact_performance
GROUP BY risk_grade;

-- 8
SELECT city_tier,
COUNT(*)
FROM fact_transactions
GROUP BY city_tier;

-- 9
SELECT MAX(nav)
FROM fact_nav;

-- 10
SELECT MIN(nav)
FROM fact_nav;