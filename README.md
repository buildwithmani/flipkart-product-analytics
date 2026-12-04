# Flipkart Product Intelligence & Analytics

An end-to-end data analytics project that transforms Flipkart product listing data into meaningful business insights using Python, Pandas, MySQL, SQL, Streamlit, and Plotly.

The project focuses on analysing product categories, subcategories, brands, pricing, discounts, customer ratings, reviews, and seller performance through an interactive dashboard.

## Project Overview

E-commerce platforms generate large amounts of product information. Analysing this information helps businesses understand product distribution, pricing strategies, customer preferences, and seller performance.

This project uses Flipkart product listing data to build an end-to-end analytics solution, covering data exploration, cleaning, transformation, database integration, SQL analysis, and interactive visualisation.

## Key Objectives

- Explore and understand the structure of raw product datasets.
- Clean and preprocess product, category, and seller data.
- Integrate multiple datasets into a MySQL database.
- Perform SQL-based business analysis.
- Develop an interactive Streamlit dashboard.
- Implement CRUD operations to manage product records.
- Present meaningful insights through interactive charts and KPIs.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and application development |
| Pandas | Data cleaning and transformation |
| MySQL | Relational database management |
| SQL | Data analysis and business queries |
| Streamlit | Interactive web dashboard |
| Plotly | Interactive data visualisation |
| SQLAlchemy | Database connectivity |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
flipkart-product-analytics/
│
├── code/
│   └── flipkart_product_analysis.ipynb
│
├── dataset/
│   ├── raw-code/
│   │   ├── product.csv
│   │   ├── category.json
│   │   └── seller.json
│   │
│   └── transformed-data/
│       ├── cleaned_product.csv
│       ├── cleaned_category.csv
│       └── cleaned_seller.csv
│
├── db/
│   ├── schema.sql
│   ├── queries.sql
│   └── validation.sql
│
├── dashboard/
│   ├── app.py
│   ├── pages/
│   │   └── product_management.py
│   │
│   └── utils/
│       ├── __init__.py
│       └── db.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Project Workflow

### Phase 1: Data Exploration

- Loaded product data from CSV files.
- Loaded category and seller data from JSON files.
- Explored dataset structure, features, and data types.
- Identified missing values, duplicate records, and inconsistencies.

### Phase 2: Data Cleaning & Transformation

- Handled missing and inconsistent values.
- Removed duplicate records where appropriate.
- Standardised column names across datasets.
- Converted columns into appropriate data types.
- Created derived fields for pricing and discount analysis.
- Exported cleaned datasets for database integration.

### Phase 3: Database Integration

- Designed relational database tables.
- Created MySQL tables for product, category, and seller information.
- Imported cleaned datasets into MySQL.
- Established appropriate primary keys and relationships.
- Validated imported records and data consistency.

### Phase 4: SQL Analysis

Performed business-oriented SQL analysis using:

- Aggregate functions: `COUNT()`, `AVG()`, `MAX()`, `MIN()`
- Filtering: `WHERE`
- Grouping: `GROUP BY`, `HAVING`
- Sorting: `ORDER BY`
- Subqueries
- Joins
- Set operations: `UNION`

The analysis focuses on identifying product distribution, category performance, brand listings, pricing trends, customer ratings, and seller performance.

### Phase 5: Interactive Dashboard

Developed an interactive Streamlit dashboard with the following analytical sections:

**Product & Category Analysis**
- Total number of products.
- Product distribution across categories and subcategories.
- Categories with the highest and lowest product listings.
- Top brands based on product listings.

**Pricing & Discount Analysis**
- Retail price versus discount price.
- Average discount percentage by category.
- Product discount distribution.
- Price comparison across products.

**Customer Rating & Review Analysis**
- Rating distribution.
- Products with the highest number of reviews.
- Relationship between ratings and review counts.
- Product rating categories.

**Seller Performance Analysis**
- Product listings by seller.
- Seller-wise stock availability.
- Seller performance comparison.

**Interactive Filters**
- Category
- Subcategory
- Brand
- Seller
- Rating
- Retail price
- Discount percentage
- Stock status

### Phase 6: CRUD Operations

Implemented product management functionality directly through the Streamlit application.

- **Create:** Add new product records.
- **Read:** Search and retrieve product information.
- **Update:** Modify existing product details.
- **Delete:** Remove product records with confirmation.

CRUD operations are connected to the MySQL database.

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/buildwithmani/flipkart-product-analytics
cd flipkart-product-analytics
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE flipkart_analytics;
```

Execute the SQL schema file:

```bash
mysql -u root -p flipkart_analytics < db/schema.sql
```

Import the cleaned datasets into the respective database tables using the database import process configured in the project.

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=flipkart_analytics
DB_USER=root
DB_PASSWORD=your_mysql_password
```

Replace the database credentials with your own configuration.

**Important:** Never commit your `.env` file or database credentials to GitHub.

### 6. Run the Streamlit Application

From the project root directory:

```bash
streamlit run dashboard/app.py
```

The application will open in your browser.

## Dashboard Preview

Add screenshots of your actual dashboard here after capturing them from the running application.

Suggested screenshots:

- Dashboard overview and KPI section.
- Product and category analysis.
- Pricing and discount analysis.
- Rating and seller analysis.
- Product management CRUD interface.

Example:

```markdown
![Dashboard Overview](screenshots/dashboard-overview.png)

![Product Analysis](screenshots/product-analysis.png)

![Product Management](screenshots/product-management.png)
```

## Key Learning Outcomes

- Practical experience in end-to-end data analytics.
- Working with CSV and JSON datasets using Pandas.
- Data cleaning, preprocessing, and transformation.
- Relational database design and MySQL integration.
- Writing analytical SQL queries.
- Building interactive dashboards with Streamlit and Plotly.
- Implementing database CRUD operations.
- Organising and managing a Python project using Git.

## Future Enhancements

- Add automated data validation and testing.
- Deploy the Streamlit dashboard to a cloud platform.
- Implement user authentication and role-based access.
- Add an AI-powered natural language analytics assistant.
- Enable users to ask business questions and retrieve insights through AI-generated SQL queries.
- Introduce automated data refresh and reporting.

## Author

**Manikandan Purushothaman**

Backend Developer | Data Science & Generative AI Learner

Areas of Interest:
- Backend Engineering
- Data Analytics
- Machine Learning
- Generative AI
- Microservices Architecture

---

*This project was developed as a practical end-to-end data analytics application using real-world e-commerce product listing data.*