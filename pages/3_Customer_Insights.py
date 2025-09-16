# pages/3_customer_insights.py
import streamlit as st
import pandas as pd
from utils.data_loader import load_customer_data

df = load_customer_data()

st.title("👥 Customer Insights")

# Returning vs One-time Customers
st.subheader("🔄 Customer Loyalty")
customer_orders = df.groupby("Customer_ID")["Total_Orders"].sum()
returning = (customer_orders > 1).sum()
one_time = (customer_orders == 1).sum()

st.metric("Returning Customers", returning)
st.metric("One-time Customers", one_time)

# Age Distribution
st.subheader("📊 Customer Age Distribution")
st.bar_chart(df["Customer_Age"].value_counts().sort_index())

# Revenue by State
st.subheader("💰 Revenue by State")
revenue_by_state = df.groupby("Customer_State")["Total_Revenue"].sum().sort_values(ascending=False)
st.bar_chart(revenue_by_state)
