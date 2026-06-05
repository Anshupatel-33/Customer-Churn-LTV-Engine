-- Total Revenue

SELECT
    ROUND(SUM(CAST(TotalCharges AS NUMERIC)),2) AS Total_Revenue
FROM customer_churn;


-- Average Monthly Revenue

SELECT
    ROUND(AVG(MonthlyCharges),2) AS Average_Monthly_Revenue
FROM customer_churn;


-- Revenue by Internet Service

SELECT
    InternetService,
    ROUND(SUM(CAST(TotalCharges AS NUMERIC)),2) AS Revenue
FROM customer_churn
GROUP BY InternetService
ORDER BY Revenue DESC;


-- Top Revenue Generating Contract Types

SELECT
    Contract,
    ROUND(SUM(CAST(TotalCharges AS NUMERIC)),2) AS Revenue
FROM customer_churn
GROUP BY Contract
ORDER BY Revenue DESC;