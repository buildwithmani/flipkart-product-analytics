
import streamlit as st
import pandas as pd
import plotly.express as px

from utils.db import fetch_data


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Flipkart Product Intelligence",
    page_icon="🛒",
    layout="wide"
)


# =====================================================
# 2. DASHBOARD FUNCTION
# =====================================================

def dashboard():

    # =====================================================
    # DASHBOARD HEADER
    # =====================================================

    st.title("🛒 Flipkart Product Intelligence Dashboard")

    st.markdown(
        """
        Explore product listings, category performance,
        brand performance, pricing, discounts, customer
        ratings and seller performance.
        """
    )

    st.divider()

    # =====================================================
    # 3. LOAD DATA FROM MYSQL
    # =====================================================

    @st.cache_data(ttl=300)
    def load_dashboard_data():

        products = fetch_data(
            "SELECT * FROM products"
        )

        categories = fetch_data(
            "SELECT * FROM categories"
        )

        sellers = fetch_data(
            "SELECT * FROM sellers"
        )

        return products, categories, sellers

    try:

        df_products, df_category, df_sellers = (
            load_dashboard_data()
        )

        if df_products.empty:
            st.warning("No product records found in the database.")
            return

        st.success("Database connected successfully!")

    except Exception as e:

        st.error(f"Unable to load dashboard data: {e}")
        return

    # =====================================================
    # 4. DATA PREPARATION
    # =====================================================

    for df in [df_products, df_category, df_sellers]:

        df.columns = df.columns.str.strip().str.lower()

    # Standardize review column names

    for df in [df_products, df_category, df_sellers]:

        if "review_count" in df.columns and "num_reviews" not in df.columns:

            df.rename(
                columns={"review_count": "num_reviews"},
                inplace=True
            )

    # Convert numerical columns

    numeric_columns = [
        "retail_price",
        "discount_price",
        "discount_percentage",
        "discount_amount",
        "rating",
        "num_reviews"
    ]

    for column in numeric_columns:

        if column in df_products.columns:

            df_products[column] = pd.to_numeric(
                df_products[column],
                errors="coerce"
            )

    # =====================================================
    # 5. GLOBAL FILTERS
    # =====================================================

    st.sidebar.title("Dashboard Filters")

    st.sidebar.caption(
        "Apply filters to explore product information."
    )

    # Category filter

    categories = sorted(
        df_products["category"].dropna().unique().tolist()
    )

    selected_categories = st.sidebar.multiselect(
        "Category",
        categories,
        default=categories
    )

    # Sub-category filter

    subcategory_options = df_products[
        df_products["category"].isin(selected_categories)
    ]["sub_category"].dropna().unique().tolist()

    selected_subcategories = st.sidebar.multiselect(
        "Sub-category",
        sorted(subcategory_options),
        default=sorted(subcategory_options)
    )

    # Brand filter

    brand_options = sorted(
        df_products["brand"].dropna().unique().tolist()
    )

    selected_brands = st.sidebar.multiselect(
        "Brand",
        brand_options,
        default=brand_options
    )

    # Seller filter

    seller_options = sorted(
        df_products["seller_name"].dropna().unique().tolist()
    )

    selected_sellers = st.sidebar.multiselect(
        "Seller",
        seller_options,
        default=seller_options
    )

    # Rating filter

    rating_min, rating_max = st.sidebar.slider(
        "Rating Range",
        min_value=0.0,
        max_value=5.0,
        value=(0.0, 5.0),
        step=0.1
    )

    # Retail price filter

    price_min = float(df_products["retail_price"].min())
    price_max = float(df_products["retail_price"].max())

    if pd.isna(price_min) or pd.isna(price_max):
        price_min, price_max = 0.0, 100000.0

    if price_min == price_max:
        price_max = price_min + 1

    selected_price = st.sidebar.slider(
        "Retail Price Range",
        min_value=price_min,
        max_value=price_max,
        value=(price_min, price_max)
    )

    # Discount filter

    discount_min = float(
        df_products["discount_percentage"].min()
    )

    discount_max = float(
        df_products["discount_percentage"].max()
    )

    if pd.isna(discount_min) or pd.isna(discount_max):
        discount_min, discount_max = 0.0, 100.0

    if discount_min == discount_max:
        discount_max = discount_min + 1

    selected_discount = st.sidebar.slider(
        "Discount Percentage",
        min_value=discount_min,
        max_value=discount_max,
        value=(discount_min, discount_max)
    )

    # Stock status filter

    stock_options = sorted(
        df_products["stock_status"].dropna().unique().tolist()
    )

    selected_stock = st.sidebar.multiselect(
        "Stock Status",
        stock_options,
        default=stock_options
    )

    # =====================================================
    # 6. APPLY GLOBAL FILTERS
    # =====================================================

    filtered_products = df_products.copy()

    filtered_products = filtered_products[
        filtered_products["category"].isin(selected_categories)
    ]

    filtered_products = filtered_products[
        filtered_products["sub_category"].isin(selected_subcategories)
    ]

    filtered_products = filtered_products[
        filtered_products["brand"].isin(selected_brands)
    ]

    filtered_products = filtered_products[
        filtered_products["seller_name"].isin(selected_sellers)
    ]

    filtered_products = filtered_products[
        filtered_products["rating"].between(
            rating_min, rating_max
        )
    ]

    filtered_products = filtered_products[
        filtered_products["retail_price"].between(
            selected_price[0], selected_price[1]
        )
    ]

    filtered_products = filtered_products[
        filtered_products["discount_percentage"].between(
            selected_discount[0], selected_discount[1]
        )
    ]

    filtered_products = filtered_products[
        filtered_products["stock_status"].isin(selected_stock)
    ]

    # =====================================================
    # 7. KPI CARDS
    # =====================================================

    st.subheader("Business Overview")

    total_products = filtered_products["product_id"].nunique()
    total_categories = filtered_products["category"].nunique()
    total_brands = filtered_products["brand"].nunique()
    total_sellers = filtered_products["seller_name"].nunique()

    avg_rating = filtered_products["rating"].mean()
    avg_discount = filtered_products["discount_percentage"].mean()
    avg_retail_price = filtered_products["retail_price"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Products", f"{total_products:,}")
    col2.metric("Categories", f"{total_categories:,}")
    col3.metric("Brands", f"{total_brands:,}")
    col4.metric("Sellers", f"{total_sellers:,}")

    col5, col6, col7 = st.columns(3)

    col5.metric(
        "Average Rating",
        f"{avg_rating:.2f}" if pd.notna(avg_rating) else "N/A"
    )

    col6.metric(
        "Average Discount",
        f"{avg_discount:.2f}%" if pd.notna(avg_discount) else "N/A"
    )

    col7.metric(
        "Average Retail Price",
        f"₹{avg_retail_price:,.2f}"
        if pd.notna(avg_retail_price) else "N/A"
    )

    st.divider()

    # =====================================================
    # 8. PRODUCT & CATEGORY ANALYSIS
    # =====================================================

    st.header("Product & Category Analysis")

    col1, col2 = st.columns(2)

    with col1:

        category_data = (
            filtered_products.groupby("category")["product_id"]
            .nunique()
            .reset_index(name="total_products")
            .sort_values("total_products", ascending=False)
        )

        fig_category = px.bar(
            category_data,
            x="category",
            y="total_products",
            title="Product Count by Category",
            text="total_products"
        )

        st.plotly_chart(
            fig_category,
            use_container_width=True
        )

    with col2:

        brand_data = (
            filtered_products.groupby("brand")["product_id"]
            .nunique()
            .reset_index(name="total_products")
            .sort_values("total_products", ascending=False)
            .head(10)
        )

        fig_brand = px.bar(
            brand_data,
            x="total_products",
            y="brand",
            orientation="h",
            title="Top 10 Brands by Product Listings",
            text="total_products"
        )

        st.plotly_chart(
            fig_brand,
            use_container_width=True
        )

    # =====================================================
    # 9. PRICING & DISCOUNT ANALYSIS
    # =====================================================

    st.header("Pricing & Discount Analysis")

    pricing_data = (
        filtered_products.groupby("category")
        .agg(
            avg_retail_price=("retail_price", "mean"),
            avg_discount_price=("discount_price", "mean")
        )
        .reset_index()
    )

    fig_pricing = px.bar(
        pricing_data,
        x="category",
        y=["avg_retail_price", "avg_discount_price"],
        barmode="group",
        title="Average Retail Price vs Discount Price",
        labels={
            "value": "Price (₹)",
            "variable": "Price Type",
            "category": "Category"
        }
    )

    st.plotly_chart(
        fig_pricing,
        use_container_width=True
    )

    discount_data = (
        filtered_products.groupby("category")["discount_percentage"]
        .mean()
        .reset_index()
        .sort_values("discount_percentage", ascending=False)
    )

    fig_discount = px.bar(
        discount_data,
        x="category",
        y="discount_percentage",
        title="Average Discount Percentage by Category",
        text_auto=".2f"
    )

    st.plotly_chart(
        fig_discount,
        use_container_width=True
    )

    # =====================================================
    # 10. RATING & CUSTOMER REVIEW ANALYSIS
    # =====================================================

    st.header("Rating & Customer Review Analysis")

    col1, col2 = st.columns(2)

    with col1:

        rating_data = filtered_products[
            filtered_products["rating"].between(0, 5)
        ].copy()

        rating_data["rating_range"] = pd.cut(
            rating_data["rating"],
            bins=[0, 1, 2, 3, 4, 5],
            labels=["0-1", "1-2", "2-3", "3-4", "4-5"],
            include_lowest=True
        )

        rating_distribution = (
            rating_data["rating_range"]
            .value_counts()
            .sort_index()
            .reset_index()
        )

        rating_distribution.columns = [
            "rating_range",
            "total_products"
        ]

        fig_rating = px.pie(
            rating_distribution,
            names="rating_range",
            values="total_products",
            hole=0.5,
            title="Product Distribution by Rating"
        )

        st.plotly_chart(
            fig_rating,
            use_container_width=True
        )

    with col2:

        review_data = filtered_products.dropna(
            subset=["rating", "num_reviews"]
        )

        fig_reviews = px.scatter(
            review_data,
            x="num_reviews",
            y="rating",
            color="category",
            hover_data=["product_name", "brand"],
            title="Product Rating vs Customer Reviews"
        )

        st.plotly_chart(
            fig_reviews,
            use_container_width=True
        )

    st.subheader("Top 10 Most Reviewed Products")

    top_reviewed = (
        filtered_products.sort_values(
            "num_reviews",
            ascending=False
        )
        [[
            "product_name",
            "brand",
            "category",
            "rating",
            "num_reviews"
        ]]
        .head(10)
    )

    st.dataframe(
        top_reviewed,
        use_container_width=True,
        hide_index=True
    )

    # =====================================================
    # 11. SELLER PERFORMANCE ANALYSIS
    # =====================================================

    st.header("Seller Performance Analysis")

    filtered_sellers = df_sellers[
        df_sellers["seller_name"].isin(selected_sellers)
    ].copy()

    col1, col2 = st.columns(2)

    with col1:

        seller_count = (
            filtered_sellers.groupby("seller_name")["product_id"]
            .nunique()
            .reset_index(name="total_products")
            .sort_values("total_products", ascending=False)
            .head(10)
        )

        fig_seller = px.bar(
            seller_count,
            x="total_products",
            y="seller_name",
            orientation="h",
            title="Top 10 Sellers by Product Listings"
        )

        st.plotly_chart(
            fig_seller,
            use_container_width=True
        )

    with col2:

        if "stock_status" in filtered_sellers.columns:

            stock_data = (
                filtered_sellers.groupby(
                    ["seller_name", "stock_status"]
                )["product_id"]
                .nunique()
                .reset_index(name="total_products")
            )

            fig_stock = px.bar(
                stock_data,
                x="seller_name",
                y="total_products",
                color="stock_status",
                barmode="stack",
                title="Seller Stock Availability"
            )

            st.plotly_chart(
                fig_stock,
                use_container_width=True
            )

    # =====================================================
    # 12. PRODUCT DATA TABLE
    # =====================================================

    st.header("Filtered Product Details")

    st.caption(
        f"Showing {len(filtered_products):,} records"
    )

    st.dataframe(
        filtered_products,
        use_container_width=True,
        hide_index=True
    )

    # =====================================================
    # 13. DATABASE SUMMARY
    # =====================================================

    st.divider()

    st.subheader("Database Record Summary")

    summary = pd.DataFrame({
        "Dataset": [
            "Products",
            "Category Catalog",
            "Seller Performance"
        ],
        "Total Records": [
            len(df_products),
            len(df_category),
            len(df_sellers)
        ]
    })

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

    # =====================================================
    # 14. FOOTER
    # =====================================================

    st.caption(
        "Flipkart Product Intelligence | "
        "Data Analytics & Visualization Project"
    )


# =====================================================
# 15. STREAMLIT NAVIGATION
# =====================================================

pages = {
    "Analytics": [
        st.Page(
            dashboard,
            title="Dashboard",
            icon="🏠",
            default=True
        )
    ],

    "Management": [
        st.Page(
            "pages/product_management.py",
            title="Product Management",
            icon="⚙️"
        )
    ]
}

pg = st.navigation(pages)

pg.run()
