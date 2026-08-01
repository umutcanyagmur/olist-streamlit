import streamlit as st
import sqlite3
import pandas as pd

conn = sqlite3.connect("olist.db")

df = pd.read_sql("SELECT * FROM fact_order_items", conn)

st.title("Olist Sales Dashboard")

# Sidebar
status_options = df["order_status"].unique().tolist()
selected_status = st.sidebar.multiselect("Order Status", status_options, default=status_options)

df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])
min_date = df["order_purchase_timestamp"].min().date()
max_date = df["order_purchase_timestamp"].max().date()
start_date, end_date = st.sidebar.date_input("Date Range", value=[min_date, max_date], min_value=min_date, max_value=max_date)

df = df[df["order_status"].isin(selected_status)]
df = df[(df["order_purchase_timestamp"].dt.date >= start_date) & (df["order_purchase_timestamp"].dt.date <= end_date)]

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Total Orders", df["order_id"].nunique())
col2.metric("Total Revenue (R$)", f"{df['revenue'].sum():,.0f}")
col3.metric("Avg Order Value (R$)", f"{df['revenue'].mean():,.2f}")

# Monthly revenue trend
monthly = df.groupby(df["order_purchase_timestamp"].dt.to_period("M").astype(str))["revenue"].sum().reset_index()
monthly.columns = ["month", "revenue"]
st.subheader("Monthly Revenue")
st.line_chart(monthly.set_index("month")["revenue"])

# Top 10 categories
cat_sql = """
    SELECT p.product_category_name_english, SUM(f.revenue) AS total_revenue
    FROM fact_order_items f
    LEFT JOIN dim_product p ON f.product_id = p.product_id
    GROUP BY p.product_category_name_english
    ORDER BY total_revenue DESC
    LIMIT 10
"""
st.subheader("Top 10 Categories by Revenue")
st.bar_chart(pd.read_sql(cat_sql, conn).set_index("product_category_name_english")["total_revenue"])

# Top 10 sellers
seller_sql = """
    SELECT seller_id, SUM(revenue) AS total_revenue
    FROM fact_order_items
    GROUP BY seller_id
    ORDER BY total_revenue DESC
    LIMIT 10
"""
st.subheader("Top 10 Sellers by Revenue")
st.dataframe(pd.read_sql(seller_sql, conn))