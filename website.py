import streamlit as st
import pandas as pd

st.set_page_config(page_title="Subham Consultancy", page_icon="🏠")

st.title("🏠 Subham Consultancy")
st.subheader("Real Estate")

st.write("Welcome to Subham Consultancy.")
st.write("Find the estimated value of your dream home.")
st.image("house_banner.jpg.jpg", use_container_width=True)

st.divider()

st.header("Customer Details")
name = st.text_input("Enter your name: ")
gmail = st.text_input("Enter your g.mail or phone: ")
age = st.number_input("Enter your age: ",min_value =1 , max_value =100)

if st.button("Submit details..."):
    if age <= 18:
        st.warning("You are underage....")
    else:
        st.success("Details submitted")

st.divider()

state_rates = {
    "Andhra Pradesh": 3500, "Arunachal Pradesh": 3000, "Assam": 4000, "Bihar": 3000,
    "Chhattisgarh": 3000, "Goa": 8000, "Gujarat": 4500, "Haryana": 6000,
    "Himachal Pradesh": 4500, "Jharkhand": 3000, "Karnataka": 6000, "Kerala": 4500,
    "Madhya Pradesh": 3500, "Maharashtra": 7000, "Manipur": 3500, "Meghalaya": 4000,
    "Mizoram": 3500, "Nagaland": 3500, "Odisha": 4000, "Punjab": 4500,
    "Rajasthan": 4000, "Sikkim": 4500, "Tamil Nadu": 5000, "Telangana": 5000,
    "Tripura": 3000, "Uttar Pradesh": 4000, "Uttarakhand": 4500, "West Bengal": 4500
}
df = pd.DataFrame(
    list(state_rates.items()),
    columns=["State", "Price"]
)

st.header("Rates in Different States")

st.dataframe(df, use_container_width=True)

st.header("Customer Requirements")
state = st.selectbox(
    "Select your state:",
    list(state_rates.keys())
)
area = st.number_input("Enter area(sq.ft.) :")
rooms = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15}

room = st.selectbox("Select number of rooms:", rooms)

if st.button("Confirm",key="confirm_state"):
    if state in state_rates:
        price = state_rates[state] * area
        st.success(f"Estimated Price: ₹{price}")
    else:
        st.error("Please enter a valid state name.")

st.divider()

st.write("Thank You.....")