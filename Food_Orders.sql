create database Online_Food_Delivery;
use Online_Food_Delivery;
show tables;
select * from food_orders;

-- Identify top-spending customers
select Customer_ID,sum(Order_Value) as Top_Spent
from food_orders
group by Customer_ID
order by Top_Spent desc
limit 10;

-- Analyze Age group vs Order Value
select `Customer age groups`,sum(Order_value) as Tot_Amt_Spent
from food_orders
group by `Customer age groups`
order by Tot_Amt_Spent desc;

-- Weekday vs weekend patterns
select Order_Day,count(Order_ID) as Count
from food_orders
group by Order_Day
order by Count desc;

-- Monthly Revenue trends
select monthname(Order_Date) as Month,
month(Order_date) as Month_No,sum(Final_Amount) as Tot_Revenue
from 
food_orders
group by Month,Month_No
order by Tot_Revenue desc;

-- Discounts and profit margin
SELECT
    Discount_Applied,
    AVG(Profit_Margin) AS Avg_Profit_Margin,
    COUNT(*) AS Total_Orders
FROM food_orders
GROUP BY Discount_Applied
ORDER BY Discount_Applied;

-- 6. High-revenue cities and cuisines

select City,Cuisine_Type,sum(Final_Amount) as High_Revenue
from food_orders
group by City,Cuisine_Type
order by High_Revenue desc;

-- Average Delivery Time by City
select City,avg(Delivery_Time_Min) as Average_Time
from food_orders
group by City
order by Average_Time;

-- Distance vs delivery delay analysis
SELECT
    ROUND(Distance_km,0) AS Distance,
    AVG(Delivery_Time_Min) AS Avg_Delivery_Time
FROM food_orders
GROUP BY Distance
ORDER BY Distance;

-- Delivery rating vs delivery time
SELECT
    Delivery_Time_Min,
    AVG(Delivery_Rating) AS Avg_Rating,
    COUNT(*) AS Total_Orders
FROM food_orders
GROUP BY Delivery_Time_Min
ORDER BY Delivery_Time_Min;

-- Top-rated restaurants
select City,Restaurant_Name,Avg(Restaurant_Rating) as Ratings
from food_orders
group by Restaurant_Name,City
order by Ratings desc
limit 10;

-- Cancellation rate by restaurant
SELECT
    Restaurant_Name,
    COUNT(*) AS Total_Orders,
    SUM(CASE WHEN Order_Status = 'Cancelled' THEN 1 ELSE 0 END) AS Cancelled_Orders,
    ROUND(
        SUM(CASE WHEN Order_Status = 'Cancelled' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Cancellation_Rate
FROM food_orders
GROUP BY Restaurant_Name
ORDER BY Cancellation_Rate DESC
limit 10;

-- Cuisine wise Performance
SELECT
    Cuisine_Type,
    SUM(Final_Amount) AS Total_Revenue
FROM food_orders
GROUP BY Cuisine_Type
ORDER BY Total_Revenue DESC;

-- Peak hour demand Analysis
SELECT
    Peak_Hour,
    COUNT(*) AS Total_Orders
FROM food_orders
WHERE Peak_Hour <> 'Unknown'
GROUP BY Peak_Hour
ORDER BY Total_Orders DESC;

-- Payment mode Analysis
SELECT
    Payment_Mode,
    COUNT(*) AS Total_Orders
FROM food_orders
GROUP BY Payment_Mode
ORDER BY Total_Orders DESC;

-- Cancellation Reason Analysis
select Cancellation_Reason,count(Order_ID) as Count from food_orders
where Cancellation_Reason<>'Not provided'
group by Cancellation_Reason
order by Count desc;

