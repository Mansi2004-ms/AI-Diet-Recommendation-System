
import streamlit as st
import joblib
import pandas as pd

# Load the model
model = joblib.load('model.pkl')

st.title('Food Nutrient Predictor')
st.write('Predict Protein (g) based on Calories (kcal)')

# Input for Calories
calories = st.slider('Calories (kcal)', min_value=0, max_value=1000, value=250)

# Make prediction
if st.button('Predict Protein'):
    # The model expects a 2D array, even for a single feature
    prediction = model.predict([[calories]])
    st.success(f'Predicted Protein (g): {prediction[0]:.2f}')
