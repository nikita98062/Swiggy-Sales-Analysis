import streamlit as st
import pandas as pd
import joblib

model = joblib.load("swiggy_model.pkl")

st.title("Swiggy Sales Prediction")

# User Inputs (ALL required columns)
state = st.text_input("State")
city = st.text_input("City")
restaurant = st.text_input("Restaurant Name")
location = st.text_input("Location")
category = st.text_input("Category")
dish = st.text_input("Dish Name")
food_category = st.text_input("Food Category")
yearmonth = st.text_input("YearMonth (e.g. 2024-01)")
dayname = st.text_input("Day Name")
price = st.number_input("Price (INR)")
rating = st.number_input("Rating")
rating_count = st.number_input("Rating Count")

if st.button("Predict"):
    data = pd.DataFrame([{
        'State': state,
        'City': city,
        'Restaurant Name': restaurant,
        'Location': location,
        'Category': category,
        'Dish Name': dish,
        'Price (INR)': price,
        'Rating': rating,
        'Rating Count': rating_count,
        'YearMonth': yearmonth,
        'DayName': dayname,
        'Food Category': food_category
    }])
    
    # Feature Engineering (same as training)
    data['price_per_rating'] = data['Price (INR)'] / (data['Rating Count'] + 1)

    prediction = model.predict(data)
    st.success(f"Predicted Value: {prediction[0]}")