-- =====================================================
-- Flipkart Product Analytics: Database Schema
-- =====================================================

CREATE DATABASE IF NOT EXISTS flipkart_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE flipkart_db;

DROP TABLE IF EXISTS seller_performance;
DROP TABLE IF EXISTS category_catalog;
DROP TABLE IF EXISTS flipkart_products;

-- 1. flipkart_products
CREATE TABLE products (
    product_id           BIGINT         NOT NULL,
    product_name         VARCHAR(500)   NOT NULL,
    category             VARCHAR(100),
    sub_category         VARCHAR(100),
    brand                VARCHAR(100),
    retail_price         DECIMAL(12,2),
    discount_price       DECIMAL(12,2),
    discount_percentage  DECIMAL(5,2),
    discount_amount      DECIMAL(12,2),
    price_difference     DECIMAL(12,2),
    rating               DECIMAL(3,2),
    num_reviews          INT,
    seller_name          VARCHAR(200),
    stock_status         VARCHAR(50),
    rating_category      VARCHAR(50),
    PRIMARY KEY (product_id)
);

-- 2. category_catalog
CREATE TABLE categories (
    product_id           BIGINT         NOT NULL,
    product_name         VARCHAR(500),
    brand                VARCHAR(100),
    retail_price         DECIMAL(12,2),
    discount_price       DECIMAL(12,2),
    discount_percentage  DECIMAL(5,2),
    discount_amount      DECIMAL(12,2),
    rating               DECIMAL(3,2),
    review_count         INT,
    product_url          VARCHAR(1000),
    main_category        VARCHAR(100),
    subcategory          VARCHAR(100),
    PRIMARY KEY (product_id)
);

-- 3. seller_performance
CREATE TABLE sellers (
    product_id       BIGINT         NOT NULL,
    product_name     VARCHAR(500),
    rating           DECIMAL(3,2),
    review_count     INT,
    stock_status     VARCHAR(50),
    rating_category  VARCHAR(50),
    seller_name      VARCHAR(200),
    PRIMARY KEY (product_id)
);