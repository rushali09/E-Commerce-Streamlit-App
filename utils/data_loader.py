import pandas as pd 
import streamlit as st

@st.cache_data
def load_customer_data():
    return pd.read_csv("data/customer_summary.csv")

@st.cache_data
def load_sales_data():
    return pd.read_csv("data/ecommerce_data.csv")