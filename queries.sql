-- 1. Profit by Region
SELECT Region,
       ROUND(SUM(Net_Sales_INR), 2) AS total_sales,
       ROUND(SUM(Profit_INR), 2) AS total_profit
FROM retail_sales
GROUP BY Region
ORDER BY total_profit DESC;

-- 2. Profit by Category
SELECT Category,
       SUM(Quantity) AS total_units,
       ROUND(SUM(Profit_INR), 2) AS total_profit
FROM retail_sales
GROUP BY Category
ORDER BY total_profit DESC;

-- 3. Monthly Sales & Profit Trend
SELECT Month,
       ROUND(SUM(Net_Sales_INR), 2) AS net_sales,
       ROUND(SUM(Profit_INR), 2) AS total_profit
FROM retail_sales
GROUP BY Month;

-- 4. Top 5 Most Profitable Stores
SELECT Store, ROUND(SUM(Profit_INR), 2) AS total_profit
FROM retail_sales
GROUP BY Store
ORDER BY total_profit DESC
LIMIT 5;

-- 5. Bottom 5 Stores by Profit
SELECT Store, ROUND(SUM(Profit_INR), 2) AS total_profit
FROM retail_sales
GROUP BY Store
ORDER BY total_profit ASC
LIMIT 5;