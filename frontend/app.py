import streamlit as st
import requests

st.title("Heart Disease Prediction (Decision Tree)")

age = st.number_input("Age")
cholesterol = st.number_input("Cholesterol")
maxhr = st.number_input("Max Heart Rate")

if st.button("Predict"):

    response = requests.post(
        "http://localhost:5000/predict",
        json={
            "age":age,
            "cholesterol":cholesterol,
            "maxhr":maxhr
        }
    )

    result = response.json()

    st.success(result["prediction"])