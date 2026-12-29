import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Calorie Expenditure Predictor", page_icon="🔥")

st.title("Predict Calorie Expenditure")
st.write("Enter workout and profile details to estimate calories burned.")

@st.cache_resource
def load_model():
    return joblib.load("hgb_calories_model.joblib")

model = load_model()

sex = st.selectbox("Sex", ["female", "male"])
age = st.number_input("Age", min_value=10, max_value=100, value=30, step=1)
height = st.number_input("Height (cm)", min_value=100.0, max_value=230.0, value=170.0, step=0.5)
weight = st.number_input("Weight (kg)", min_value=30.0, max_value=200.0, value=70.0, step=0.5)
duration = st.number_input("Duration (min)", min_value=1.0, max_value=120.0, value=20.0, step=1.0)
heart_rate = st.number_input("Heart Rate (bpm)", min_value=50.0, max_value=220.0, value=105.0, step=1.0)
body_temp = st.number_input("Body Temp (°C)", min_value=35.0, max_value=42.0, value=40.0, step=0.1)

if st.button("Predict Calories"):
    sex_male = 1 if sex == "male" else 0

    row = [age, height, weight, duration, heart_rate, body_temp, sex_male]
    columns = ["Age", "Height", "Weight", "Duration", "Heart_Rate", "Body_Temp", "Sex_male"]
    input_df = pd.DataFrame([row], columns=columns)

    feature_names = getattr(model, "feature_names_in_", None)
    if feature_names is not None:
        input_df = input_df.reindex(columns=feature_names, fill_value=0)

    pred = model.predict(input_df)[0]
    pred = float(np.clip(pred, 0, None))

    st.success(f"Estimated Calories: {pred:.2f} kcal")