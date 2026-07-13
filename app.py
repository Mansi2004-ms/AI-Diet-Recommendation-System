import streamlit as st
import pandas as pd

# -----------------------------------------------------
# Page Configuration
# -----------------------------------------------------

st.set_page_config(
    page_title="AI Diet Recommendation System",
    page_icon="🥗",
    layout="centered"
)

st.title("🥗 AI Diet Recommendation System")

st.write(
    "Enter your details to receive a personalized daily calorie estimate "
    "and a sample diet recommendation."
)

# -----------------------------------------------------
# User Inputs
# -----------------------------------------------------

age = st.number_input("Age", 10, 80, 22)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

height = st.number_input(
    "Height (cm)",
    100,
    220,
    170
)

weight = st.number_input(
    "Weight (kg)",
    30,
    200,
    65
)

activity = st.selectbox(
    "Activity Level",
    [
        "Sedentary",
        "Lightly Active",
        "Moderately Active",
        "Very Active"
    ]
)

goal = st.selectbox(
    "Goal",
    [
        "Weight Loss",
        "Maintain Weight",
        "Weight Gain"
    ]
)

# -----------------------------------------------------
# BMI
# -----------------------------------------------------

height_m = height / 100

bmi = weight / (height_m ** 2)

if bmi < 18.5:
    bmi_status = "Underweight"
elif bmi < 25:
    bmi_status = "Normal"
elif bmi < 30:
    bmi_status = "Overweight"
else:
    bmi_status = "Obese"

# -----------------------------------------------------
# BMR Calculation
# -----------------------------------------------------

if gender == "Male":

    bmr = 10 * weight + 6.25 * height - 5 * age + 5

else:

    bmr = 10 * weight + 6.25 * height - 5 * age - 161

# -----------------------------------------------------
# Activity Factor
# -----------------------------------------------------

activity_factor = {
    "Sedentary": 1.2,
    "Lightly Active": 1.375,
    "Moderately Active": 1.55,
    "Very Active": 1.725
}

daily_calories = bmr * activity_factor[activity]

# -----------------------------------------------------
# Goal Adjustment
# -----------------------------------------------------

if goal == "Weight Loss":
    daily_calories -= 500

elif goal == "Weight Gain":
    daily_calories += 500

# -----------------------------------------------------
# Recommendation Button
# -----------------------------------------------------

if st.button("Generate Diet Plan"):

    st.subheader("📊 Health Summary")

    st.write(f"### BMI : **{bmi:.2f}**")

    st.write(f"### Category : **{bmi_status}**")

    st.write(f"### Recommended Calories : **{daily_calories:.0f} kcal/day**")

    st.markdown("---")

    st.subheader("🥣 Suggested Diet Plan")

    st.write("### 🍳 Breakfast")
    st.write("- Oats")
    st.write("- Banana")
    st.write("- Milk")

    st.write("### 🍛 Lunch")
    st.write("- Brown Rice")
    st.write("- Dal")
    st.write("- Grilled Chicken / Paneer")
    st.write("- Salad")

    st.write("### 🍎 Evening Snack")
    st.write("- Apple")
    st.write("- Almonds")

    st.write("### 🍽 Dinner")
    st.write("- Chapati")
    st.write("- Mixed Vegetables")
    st.write("- Curd")

    st.markdown("---")

    st.subheader("💡 Health Tips")

    st.success("✅ Drink 2–3 liters of water daily.")

    st.success("✅ Exercise for at least 30 minutes.")

    st.success("✅ Eat more fruits and vegetables.")

    st.success("✅ Avoid excessive sugar and processed food.")

    st.success("✅ Sleep for 7–8 hours every night.")
