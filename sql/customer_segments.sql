-- Customer Segmentation by Tenure

SELECT
    CASE
        WHEN tenure <= 12 THEN 'New Customer'
        WHEN tenure <= 24 THEN 'Regular Customer'
        WHEN tenure <= 48 THEN 'Loyal Customer'
        ELSE 'VIP Customer'
    END AS Customer_Segment,
    COUNT(*) AS Total_Customers
FROM customer_churn
GROUP BY Customer_Segment
ORDER BY Total_Customers DESC;


-- Segment Revenue Analysis

SELECT
    CASE
        WHEN tenure <= 12 THEN 'New Customer'
        WHEN tenure <= 24 THEN 'Regular Customer'
        WHEN tenure <= 48 THEN 'Loyal Customer'
        ELSE 'VIP Customer'
    END AS Customer_Segment,

    ROUND(
        AVG(MonthlyCharges),
        2
    ) AS Avg_Monthly_Spend

FROM customer_churn

GROUP BY Customer_Segment

ORDER BY Avg_Monthly_Spend DESC;