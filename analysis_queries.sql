-- Supermarket Sales Analysis V2
-- Load the worksheet into a SQL table named blinkit_grocery_data.

-- 1. Overall sales KPIs
SELECT
    SUM(Sales) AS total_sales,
    AVG(Sales) AS average_sales_per_record,
    AVG("Item Visibility") AS average_item_visibility,
    COUNT(*) AS total_records
FROM blinkit_grocery_data;

-- 2. Top four categories' share of sales
WITH category_sales AS (
    SELECT "Item Type" AS item_type, SUM(Sales) AS sales
    FROM blinkit_grocery_data
    GROUP BY "Item Type"
),
ranked AS (
    SELECT item_type, sales,
           ROW_NUMBER() OVER (ORDER BY sales DESC) AS sales_rank
    FROM category_sales
)
SELECT
    SUM(CASE WHEN sales_rank <= 4 THEN sales ELSE 0 END) AS top_four_sales,
    SUM(sales) AS total_sales,
    100.0 * SUM(CASE WHEN sales_rank <= 4 THEN sales ELSE 0 END)
        / NULLIF(SUM(sales), 0) AS top_four_share_pct
FROM ranked;

-- 3. Category sales ranking
SELECT "Item Type", SUM(Sales) AS total_sales
FROM blinkit_grocery_data
GROUP BY "Item Type"
ORDER BY total_sales DESC;

-- 4. Sales by outlet type
SELECT "Outlet Type", SUM(Sales) AS total_sales,
       AVG(Sales) AS average_sales_per_record, COUNT(*) AS records
FROM blinkit_grocery_data
GROUP BY "Outlet Type"
ORDER BY total_sales DESC;

-- 5. Low Fat vs Regular sales by outlet
SELECT "Outlet Type", "Item Fat Content", SUM(Sales) AS total_sales
FROM blinkit_grocery_data
GROUP BY "Outlet Type", "Item Fat Content"
ORDER BY "Outlet Type", "Item Fat Content";

-- 6. Category contribution across outlet types
SELECT "Outlet Type", "Item Type", SUM(Sales) AS total_sales
FROM blinkit_grocery_data
GROUP BY "Outlet Type", "Item Type"
ORDER BY "Outlet Type", total_sales DESC;

-- 7. Visibility and sales summary
SELECT "Outlet Type",
       AVG("Item Visibility") AS average_visibility,
       AVG(Sales) AS average_sales,
       SUM(Sales) AS total_sales
FROM blinkit_grocery_data
GROUP BY "Outlet Type";

-- 8. Statistical sales distribution
SELECT AVG(Sales) AS mean_sales,
       MIN(Sales) AS minimum_sales,
       MAX(Sales) AS maximum_sales
FROM blinkit_grocery_data;
-- Median, standard deviation and IQR are database-specific; calculate in Python
-- or use the equivalent percentile/stddev functions in your SQL engine.
