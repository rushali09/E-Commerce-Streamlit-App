import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
from utils.data_loader import load_customer_data

df = load_customer_data()
st.title("Customer Summary")

st.write("Dataset preview:")
st.dataframe(df.head())


# KPI's Total custoemr, avg orders, avg satisfaction 
# KPI metrics

st.metric("Total Customer", df["Customer_ID"].nunique())
st.metric("Average Orders per Customer", round(df["Total_Orders"].mean(),2))
st.metric("Average Satisfaction", round(df["Avg_Satisfaction"].mean(), 2))


# st.subheader("Total Revenue by State")
# # Which State brings the most revenue
# # Group by State and sum the revenue in ascending order
# revenue_by_state= df.groupby("Customer_State")["Total_Revenue"].sum().sort_values(ascending = False) 
# st.bar_chart(revenue_by_state)

# Chart 1: Revenue by State
# Using Altair for better customization
# Altair is a declarative statistical visualization library for python 
# Streamlit's built charts are limited in customization 
# Altair gives full control over the chart customization

st.subheader("Total Revenue by State")
revenue_by_state = (
    df.groupby("Customer_State")["Total_Revenue"]
      .sum()
      .reset_index()
      .sort_values("Total_Revenue", ascending=False)
)

chart = (
    alt.Chart(revenue_by_state)
    .mark_bar()
    .encode(
        x=alt.X("Total_Revenue:Q", title="Total Revenue"),
        y=alt.Y("Customer_State:N", sort="-x", title="State"),  # sort by revenue
        tooltip=["Customer_State", "Total_Revenue"]
    )
)
st.altair_chart(chart, use_container_width=True)



# Chart 2: Average order value distribution
import altair as alt

st.subheader("Average Order Value Distribution")
chart = (
    alt.Chart(df)
    .mark_bar()
    .encode(
        alt.X("Avg_Order_Value", bin=alt.Bin(maxbins=30), title="Avg Order Value"),
        alt.Y("count()", title="Number of Customers")
    )
)
st.altair_chart(chart, use_container_width=True)


# --- Chart 5: Average Satisfaction by State ---
st.subheader("Customer Satisfaction by State")
satisfaction_by_state = df.groupby("Customer_State")["Avg_Satisfaction"].mean().sort_values(ascending=True)
st.bar_chart(satisfaction_by_state)