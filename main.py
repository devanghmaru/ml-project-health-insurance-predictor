import streamlit as st
import pandas as pd
from prediction_helper import predict

# Page Configuration (Dashboard ka look and feel)
st.set_page_config(
    page_title="Health Insurance Predictor",
    page_icon="🏥",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
        font-weight: bold;
    }
    .prediction-box {
        padding: 20px;
        border-radius: 10px;
        background-color: #ffffff;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# App Header
st.title("🏥 Health Insurance Cost Prediction")
st.markdown("Please fill in the details below to estimate your health insurance premium.")
st.divider()

# Creating Form Layout using Columns
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("👤 Personal Details")
    age = st.number_input("Age", min_value=18, max_value=100, value=25)
    gender = st.selectbox("Gender", ['Male', 'Female'])
    marital_status = st.selectbox("Marital Status", ['Unmarried', 'Married'])
    employment_status = st.selectbox("Employment Status", ['Salaried', 'Self-Employed', 'Freelancer', 'Other'])

with col2:
    st.subheader("⚖️ Physical Metrics")
    bmi_category = st.selectbox("BMI Category", ['Normal', 'Obesity', 'Overweight', 'Underweight'])
    number_of_dep = st.number_input("Number of Department ", min_value=0, max_value=20, value=1)
    smoking_status = st.selectbox("Smoking Status",
                                  ['Regular', 'Occasional'])
    genetical_risk = st.number_input("Genetical Risk Score", min_value=0, max_value=5, value=0, step=1)

with col3:
    st.subheader("💰 Financial & Plan")
    income_lakhs = st.number_input("Annual Income (in Lakhs)", min_value=0, step=1, max_value=200)
    medical_history = st.selectbox("Medical History", [
        'No Disease', 'Diabetes', 'High blood pressure',
        'Diabetes & High blood pressure', 'Thyroid', 'Heart disease',
        'High blood pressure & Heart disease', 'Diabetes & Thyroid',
        'Diabetes & Heart disease'
    ])
    insurance_plan = st.selectbox("Insurance Plan", ['Bronze', 'Silver', 'Gold'])
    region = st.selectbox("Region", ['Northwest', 'Southeast', 'Northeast', 'Southwest'])

st.divider()

#create input dictionary for input value
input_value = {
    "Age": age,
    "Gender": gender,
    "Marital Status": marital_status,
    "Employment Status": employment_status,
    "bmi category": bmi_category,
    "number_of_dep": number_of_dep,
    "smoking_status": smoking_status,
    "genetical_risk": genetical_risk,
    "income_lakhs": income_lakhs,
    "medical_history": medical_history,
    "insurance_plan": insurance_plan,
    "region": region
}


# Prediction Button
st.markdown("---")
if st.button("Predict Insurance Cost"):
   prediction =  predict(input_value)
   st.success(f'Predicted Insurance Cost: {prediction}')

