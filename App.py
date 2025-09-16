# main entry page for the application

# importing streamlit library
import streamlit as st 

# Setting up the page configuration
# To be declared only once in the main file
# Otherwise it will throw an error
st.set_page_config(
    page_title = "E-commerce Dashboard",
    page_icon = "🛒", 
    layout= "wide"
)


st.title("Welcome to E-commerce Dashboard 🛍️")
st.markdown("""  
This is an E-commerce Dashboard application built using Streamlit.
""")


