
import streamlit as st
import pandas as pd

from utils.db import fetch_data, execute_query

st.set_page_config(
    page_title="Product Management",
    page_icon="🛒",
    layout="wide"
)

st.title("Product Management")
st.write("Create, view, update and delete product records.")

# --------------------------------------------------
# READ
# --------------------------------------------------

st.header("1. View Products")

search_id = st.number_input(
    "Search using Product ID",
    min_value=0,
    step=1,
    value=0
)

if search_id > 0:
    df = fetch_data(
        """
        SELECT * FROM products
        WHERE product_id = :product_id
        """,
        {"product_id": int(search_id)}
    )
else:
    df = fetch_data(
        "SELECT * FROM products LIMIT 100"
    )

st.dataframe(df, use_container_width=True)

st.divider()

# --------------------------------------------------
# CREATE
# --------------------------------------------------

st.header("2. Add New Product")

with st.form("create_product_form"):

    product_id = st.number_input(
        "Product ID", min_value=1, step=1
    )

    product_name = st.text_input("Product Name")
    category = st.text_input("Category")
    sub_category = st.text_input("Sub Category")
    brand = st.text_input("Brand")
    seller_name = st.text_input("Seller Name")

    retail_price = st.number_input(
        "Retail Price", min_value=0.0
    )

    discount_price = st.number_input(
        "Discount Price", min_value=0.0
    )

    rating = st.number_input(
        "Rating", min_value=0.0, max_value=5.0,
        step=0.1
    )

    num_reviews = st.number_input(
        "Number of Reviews", min_value=0, step=1
    )

    stock_status = st.selectbox(
        "Stock Status",
        ["In Stock", "Out of Stock"]
    )

    create_button = st.form_submit_button("Add Product")

    if create_button:

        if not product_name.strip():
            st.error("Product name is required.")

        elif discount_price > retail_price:
            st.error("Discount price cannot exceed retail price.")

        else:
            discount_amount = retail_price - discount_price

            discount_percentage = (
                (discount_amount / retail_price) * 100
                if retail_price > 0 else 0
            )

            price_difference = discount_amount

            query = """
                INSERT INTO products (
                    product_id,
                    product_name,
                    category,
                    sub_category,
                    brand,
                    retail_price,
                    discount_price,
                    discount_percentage,
                    discount_amount,
                    price_difference,
                    rating,
                    num_reviews,
                    seller_name,
                    stock_status
                )
                VALUES (
                    :product_id,
                    :product_name,
                    :category,
                    :sub_category,
                    :brand,
                    :retail_price,
                    :discount_price,
                    :discount_percentage,
                    :discount_amount,
                    :price_difference,
                    :rating,
                    :num_reviews,
                    :seller_name,
                    :stock_status
                )
            """

            params = {
                "product_id": int(product_id),
                "product_name": product_name,
                "category": category,
                "sub_category": sub_category,
                "brand": brand,
                "retail_price": retail_price,
                "discount_price": discount_price,
                "discount_percentage": discount_percentage,
                "discount_amount": discount_amount,
                "price_difference": price_difference,
                "rating": rating,
                "num_reviews": int(num_reviews),
                "seller_name": seller_name,
                "stock_status": stock_status
            }

            try:
                execute_query(query, params)
                st.success("Product added successfully!")
                st.cache_data.clear()
                st.rerun()

            except Exception as e:
                st.error(f"Unable to add product: {e}")

st.divider()

# --------------------------------------------------
# UPDATE
# --------------------------------------------------

st.header("3. Update Product")

update_id = st.number_input(
    "Enter Product ID to Update",
    min_value=1,
    step=1,
    key="update_product_id"
)

if st.button("Load Product"):

    product = fetch_data(
        """
        SELECT * FROM products
        WHERE product_id = :product_id
        """,
        {"product_id": int(update_id)}
    )

    if not product.empty:
        st.session_state["product_to_update"] = product.iloc[0].to_dict()
    else:
        st.session_state.pop("product_to_update", None)
        st.warning("Product not found.")

if "product_to_update" in st.session_state:

    product = st.session_state["product_to_update"]

    with st.form("update_product_form"):

        new_name = st.text_input(
            "Product Name",
            value=product["product_name"] or ""
        )

        new_retail_price = st.number_input(
            "Retail Price",
            min_value=0.0,
            value=float(product["retail_price"] or 0)
        )

        new_discount_price = st.number_input(
            "Discount Price",
            min_value=0.0,
            value=float(product["discount_price"] or 0)
        )

        new_rating = st.number_input(
            "Rating",
            min_value=0.0,
            max_value=5.0,
            value=float(product["rating"] or 0),
            step=0.1
        )

        new_stock_status = st.selectbox(
            "Stock Status",
            ["In Stock", "Out of Stock"],
            index=(
                0 if product["stock_status"] == "In Stock" else 1
            )
        )

        update_button = st.form_submit_button("Update Product")

        if update_button:

            if new_discount_price > new_retail_price:
                st.error("Discount price cannot exceed retail price.")

            else:
                discount_amount = new_retail_price - new_discount_price

                discount_percentage = (
                    discount_amount / new_retail_price * 100
                    if new_retail_price > 0 else 0
                )

                query = """
                    UPDATE products
                    SET
                        product_name = :product_name,
                        retail_price = :retail_price,
                        discount_price = :discount_price,
                        discount_percentage = :discount_percentage,
                        discount_amount = :discount_amount,
                        price_difference = :price_difference,
                        rating = :rating,
                        stock_status = :stock_status
                    WHERE product_id = :product_id
                """

                params = {
                    "product_id": int(product["product_id"]),
                    "product_name": new_name,
                    "retail_price": new_retail_price,
                    "discount_price": new_discount_price,
                    "discount_percentage": discount_percentage,
                    "discount_amount": discount_amount,
                    "price_difference": discount_amount,
                    "rating": new_rating,
                    "stock_status": new_stock_status
                }

                try:
                    execute_query(query, params)
                    st.success("Product updated successfully!")
                    st.session_state.pop("product_to_update", None)
                    st.cache_data.clear()
                    st.rerun()

                except Exception as e:
                    st.error(f"Unable to update product: {e}")

st.divider()

# --------------------------------------------------
# DELETE
# --------------------------------------------------

st.header("4. Delete Product")

delete_id = st.number_input(
    "Enter Product ID to Delete",
    min_value=1,
    step=1,
    key="delete_product_id"
)

confirm_delete = st.checkbox(
    "I confirm that I want to delete this product."
)

if st.button("Delete Product", type="primary"):

    if confirm_delete:

        try:
            rows_deleted = execute_query(
                """
                DELETE FROM products
                WHERE product_id = :product_id
                """,
                {"product_id": int(delete_id)}
            )

            if rows_deleted > 0:
                st.success("Product deleted successfully!")
                st.cache_data.clear()
                st.rerun()
            else:
                st.warning("Product ID not found.")

        except Exception as e:
            st.error(f"Unable to delete product: {e}")

    else:
        st.warning("Please confirm before deleting.")
