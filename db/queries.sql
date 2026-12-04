
-- Q1. Aggregate functions: overall price and rating summary
SELECT COUNT(*) AS total_products,
       ROUND(AVG(discount_price), 2) AS avg_price,
       MAX(discount_price) AS max_price,
       MIN(discount_price) AS min_price,
       ROUND(AVG(rating), 2) AS avg_rating
FROM products;

-- Q2. GROUP BY + ORDER BY: products and average price per category
SELECT category, COUNT(*) AS products,
       ROUND(AVG(discount_price), 2) AS avg_price
FROM products
GROUP BY category
ORDER BY products DESC;

-- Q3. GROUP BY + MIN/MAX: price range per category
SELECT category, MIN(discount_price) AS cheapest, MAX(discount_price) AS costliest
FROM products
GROUP BY category
ORDER BY costliest DESC;

-- Q4. WHERE + ORDER BY: top 10 discounts among well-reviewed products
SELECT product_name, brand, retail_price, discount_price, discount_percentage, rating
FROM products
WHERE rating >= 4 AND num_reviews >= 100
ORDER BY discount_percentage DESC
LIMIT 10;

-- Q5. HAVING: brands with at least 50 products and an average rating of 4 or more
SELECT brand, COUNT(*) AS products, ROUND(AVG(rating), 2) AS avg_rating
FROM products
GROUP BY brand
HAVING COUNT(*) >= 50 AND AVG(rating) >= 4
ORDER BY avg_rating DESC;

-- Q6. Subquery: products priced above the overall average price
SELECT product_name, brand, discount_price
FROM products
WHERE discount_price > (SELECT AVG(discount_price) FROM products)
ORDER BY discount_price DESC
LIMIT 20;

-- Q7. Correlated subquery: products rated above their own category average
SELECT p.product_name, p.category, p.rating
FROM products p
WHERE p.rating > (SELECT AVG(rating) FROM products WHERE category = p.category)
ORDER BY p.rating DESC
LIMIT 20;

-- Q8. Subquery with IN: categories whose average discount beats the overall average
SELECT category, ROUND(AVG(discount_percentage), 2) AS avg_discount
FROM products
WHERE category IN (
    SELECT category FROM products
    GROUP BY category
    HAVING AVG(discount_percentage) > (SELECT AVG(discount_percentage) FROM products)
)
GROUP BY category
ORDER BY avg_discount DESC;

-- Q9. JOIN: products with their seller stock status and review counts
SELECT p.product_name, p.brand, s.seller_name, s.stock_status, s.num_reviews
FROM products p
JOIN sellers s ON p.product_id = s.product_id
ORDER BY s.num_reviews DESC
LIMIT 20;

-- Q10. JOIN + GROUP BY + HAVING: best sellers (at least 20 products), by average rating
SELECT s.seller_name, COUNT(*) AS products,
       ROUND(AVG(s.rating), 2) AS avg_rating,
       SUM(s.num_reviews) AS total_reviews
FROM sellers s
JOIN products p ON p.product_id = s.product_id
GROUP BY s.seller_name
HAVING COUNT(*) >= 20
ORDER BY avg_rating DESC
LIMIT 10;

-- Q11. JOIN across three tables: product category vs catalog category
SELECT c.category AS catalog_category, p.category AS product_category, COUNT(*) AS products
FROM categories c
JOIN products p ON c.product_id = p.product_id
GROUP BY c.category, p.category
ORDER BY products DESC
LIMIT 20;

-- Q12. LEFT JOIN: out-of-stock share per seller
SELECT s.seller_name,
       COUNT(*) AS products,
       SUM(s.stock_status LIKE '%out%') AS out_of_stock,
       ROUND(100 * SUM(s.stock_status LIKE '%out%') / COUNT(*), 1) AS out_of_stock_pct
FROM sellers s
GROUP BY s.seller_name
HAVING COUNT(*) >= 20
ORDER BY out_of_stock_pct DESC;

-- Q13. UNION ALL: 5 highest-rated and 5 lowest-rated products in one list
(SELECT 'Top rated' AS group_label, product_name, rating, num_reviews
 FROM products WHERE num_reviews >= 100
 ORDER BY rating DESC LIMIT 5)
UNION ALL
(SELECT 'Lowest rated', product_name, rating, num_reviews
 FROM products WHERE num_reviews >= 100
 ORDER BY rating ASC LIMIT 5);

-- Q14. UNION: all distinct brands appearing in either table
SELECT brand FROM products
UNION
SELECT brand FROM categories
ORDER BY brand;

-- Q15. GROUP BY: does the rating category affect review volume?
SELECT rating_category, COUNT(*) AS products,
       ROUND(AVG(num_reviews), 0) AS avg_reviews,
       ROUND(AVG(discount_percentage), 2) AS avg_discount
FROM products
GROUP BY rating_category
ORDER BY avg_reviews DESC;