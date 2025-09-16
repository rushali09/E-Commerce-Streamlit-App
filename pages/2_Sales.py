# pages/2_sales_overview.py
import streamlit as st
import pandas as pd
from utils.data_loader import load_sales_data

df = load_sales_data()

st.title("🛒 Sales Overview")

st.metric("Total Orders", df["Order_ID"].nunique())
st.metric("Total Revenue", round(df["Revenue"].sum(), 2))
st.metric("Average Order Value", round(df["Revenue"].mean(), 2))

# Revenue over time
st.subheader("📈 Revenue Over Time")
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
revenue_over_time = df.groupby(df["Order_Date"].dt.to_period("M"))["Revenue"].sum().reset_index()
revenue_over_time["Order_Date"] = revenue_over_time["Order_Date"].astype(str)
st.line_chart(revenue_over_time.set_index("Order_Date"))

# Top products
st.subheader("Top 10 Products by Revenue")
top_products = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False).head(10)
st.bar_chart(top_products)
