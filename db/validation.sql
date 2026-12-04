
-- =====================================================
-- SECTION 1: ROW COUNTS
-- =====================================================

-- Q1. Row count per table (compare with CSV row counts)
SELECT 'products' AS table_name, COUNT(*) AS row_count FROM products
UNION ALL
SELECT 'categories', COUNT(*) FROM categories
UNION ALL
SELECT 'sellers', COUNT(*) FROM sellers;

-- =====================================================
-- SECTION 2: DUPLICATE CHECKS (expected: no rows)
-- =====================================================

-- Q2. Duplicate product_id in products
SELECT product_id, COUNT(*) AS copies
FROM products GROUP BY product_id HAVING COUNT(*) > 1;

-- Q3. Duplicate product_id in categories
SELECT product_id, COUNT(*) AS copies
FROM categories GROUP BY product_id HAVING COUNT(*) > 1;

-- Q4. Duplicate product_id in sellers
SELECT product_id, COUNT(*) AS copies
FROM sellers GROUP BY product_id HAVING COUNT(*) > 1;

-- Q5. Duplicate product names within the same brand (informational)
SELECT product_name, brand, COUNT(*) AS copies
FROM products GROUP BY product_name, brand HAVING COUNT(*) > 1
LIMIT 20;

-- =====================================================
-- SECTION 3: NULL CHECKS
-- =====================================================

-- Q6. Nulls in products (expected: only null_rating above 0)
SELECT
    SUM(product_id IS NULL)          AS null_product_id,
    SUM(product_name IS NULL)        AS null_product_name,
    SUM(category IS NULL)            AS null_category,
    SUM(brand IS NULL)               AS null_brand,
    SUM(retail_price IS NULL)        AS null_retail_price,
    SUM(discount_price IS NULL)      AS null_discount_price,
    SUM(discount_percentage IS NULL) AS null_discount_pct,
    SUM(rating IS NULL)              AS null_rating,
    SUM(num_reviews IS NULL)         AS null_num_reviews,
    SUM(seller_name IS NULL)         AS null_seller_name
FROM products;

-- Q7. Nulls in categories
SELECT
    SUM(product_id IS NULL)      AS null_product_id,
    SUM(product_name IS NULL)    AS null_product_name,
    SUM(brand IS NULL)           AS null_brand,
    SUM(retail_price IS NULL)    AS null_retail_price,
    SUM(rating IS NULL)          AS null_rating,
    SUM(main_category IS NULL)   AS null_main_category,
    SUM(subcategory IS NULL)     AS null_subcategory
FROM categories;

-- Q8. Nulls in seller_performance
SELECT
    SUM(product_id IS NULL)      AS null_product_id,
    SUM(rating IS NULL)          AS null_rating,
    SUM(review_count IS NULL)    AS null_review_count,
    SUM(seller_name IS NULL)     AS null_seller_name
FROM sellers;

-- =====================================================
-- SECTION 4: INTEGRITY & CONSISTENCY CHECKS (expected: 0)
-- =====================================================

-- Q9. Ratings outside 0 to 5 in products
SELECT COUNT(*) AS invalid_ratings
FROM products WHERE rating NOT BETWEEN 0 AND 5;

-- Q10. Discount percentage outside 0 to 100
SELECT COUNT(*) AS invalid_discount_pct
FROM products WHERE discount_percentage NOT BETWEEN 0 AND 100;

-- Q11. Negative prices
SELECT COUNT(*) AS negative_prices
FROM products WHERE retail_price < 0 OR discount_price < 0;

-- Q12. Discount price greater than retail price
SELECT COUNT(*) AS price_conflicts
FROM products WHERE discount_price > retail_price;

-- Q13. discount_amount does not equal retail_price - discount_price
SELECT COUNT(*) AS amount_mismatch
FROM products
WHERE ABS((retail_price - discount_price) - discount_amount) > 0.01;

-- Q14. Negative review counts
SELECT COUNT(*) AS negative_reviews
FROM flipkarproductst_products WHERE num_reviews < 0;

-- Q15. Seller rows with no matching product
SELECT COUNT(*) AS orphan_sellers
FROM sellers s
LEFT JOIN products p ON s.product_id = p.product_id
WHERE p.product_id IS NULL;

-- Q16. Category rows with no matching product
SELECT COUNT(*) AS orphan_categories
FROM categories c
LEFT JOIN products p ON c.product_id = p.product_id
WHERE p.product_id IS NULL;

-- Q17. Products with no seller row
SELECT COUNT(*) AS products_without_seller
FROM products p
LEFT JOIN sellers s ON p.product_id = s.product_id
WHERE s.product_id IS NULL;

-- Q18. Same product_id with a different rating in products and sellers
SELECT COUNT(*) AS rating_mismatch
FROM products p
JOIN sellers s ON p.product_id = s.product_id
WHERE p.rating <> s.rating;

-- Q19. Leading or trailing spaces in text columns
SELECT COUNT(*) AS untrimmed_text
FROM products
WHERE brand <> TRIM(brand) OR category <> TRIM(category) OR product_name <> TRIM(product_name);

-- Q20. Empty-string values that should be NULL
SELECT COUNT(*) AS empty_strings
FROM products
WHERE brand = '' OR category = '' OR seller_name = '';