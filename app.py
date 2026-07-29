import streamlit as st
import requests


st.title("Platinum Credit Card")
st.write("A new credit card for Zoomers")

with st.form("submit_application"):
    age = st.number_input("Your age", min_value=18)
    income = st.number_input("Your income, in thousands of rubles", min_value=0)
    education = st.checkbox("I have a higher education degree")
    work = st.checkbox("I have stable employment")
    car = st.checkbox("I own a car")
    submit = st.form_submit_button("Submit application")

if submit:
    data = {
        "age": age,
        "income": income,
        "education": education,
        "work": work,
        "car": car,
    }
    response = requests.post("http://127.0.0.1:8000/score", json=data)
    if response.json()["approved"]:
        st.success("Congratulations, your credit application has been approved!")
    else:
        st.success("We found an alternative for you: a Black debit card with 5% cashback.")
