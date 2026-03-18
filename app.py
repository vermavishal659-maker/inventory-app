import streamlit as st
import pandas as pd
import base64

st.set_page_config(page_title="Inventory Login", layout="wide")

# Function to load local background image
def add_bg(image_file):
    with open(image_file, "rb") as file:
        encoded_string = base64.b64encode(file.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded_string}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

USERNAME = "admin"
PASSWORD = "1234"

# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# LOGIN PAGE
def login():
    # Add background
    add_bg("background.jpg")
    
    col1, col2, col3 = st.columns([2,1,1])

    with col1:
     st.title("Electrical Inventory Login")

     username = st.text_input("Username")
     password = st.text_input("Password", type="password")

     if st.button("Login"):
         if username == USERNAME and password == PASSWORD:
             st.session_state.logged_in = True
             st.rerun()
         else:
             st.error("Invalid Username or Password")


# DASHBOARD
def dashboard():
    st.title("Inventory Dashboard")
    st.write("Welcome to the system")

    menu = st.sidebar.selectbox(
    "Menu",
    ["Dashboard","Add Product","Inventory"]
    )

    if menu == "Dashboard":
     st.header("Dashboard")

     col1,col2,col3 = st.columns(3)

     with col1:
        st.metric("Total Products", 10)

     with col2:
        st.metric("Total Stock", 250)

     with col3:
        st.metric("Inventory Value", "₹45,000")


    if menu == "Add Product":
     st.header("Add Product")

     product = st.text_input("Product Name")
     brand = st.text_input("Brand")
     quantity = st.number_input("Quantity")
     price = st.number_input("Price")

     if st.button("Add Product"):
        st.success("Product Added Successfully")


    if menu == "Inventory":
     st.header("Inventory List")

     data = pd.DataFrame({
        "Product":["LED Bulb","Fan"],
        "Brand":["Philips","Havells"],
        "Quantity":[120,40],
        "Price":[120,2500]
     })

     st.dataframe(data)

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

# APP FLOW
if st.session_state.logged_in:
    dashboard()
else:
    login()