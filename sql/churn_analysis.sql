-- Overall Churn Analysis

SELECT
    Churn,
    COUNT(*) AS Total_Customers
FROM customer_churn
GROUP BY Churn;


-- Churn Rate Percentage

SELECT
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS Churn_Rate_Percentage
FROM customer_churn;


-- Churn by Contract Type

SELECT
    Contract,
    COUNT(*) AS Customers,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END) AS Churned_Customers
FROM customer_churn
GROUP BY Contract
ORDER BY Churned_Customers DESC;