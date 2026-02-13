import pandas as pd
from joblib import load

model_rest  = load("artifacts\model_rest.joblib")
model_young = load("artifacts\model_young.joblib")

scaler_rest = load("artifacts\scaler_rest.joblib")
scaler_young = load("artifacts\scaler_young.joblib")

def calculate_risk_score(medical_history):
    risk_score = {
        "diabetes": 6,
        "heart disease": 8,
        "high blood pressure": 6,
        "thyroid":  5,
        "no disease": 0,
        "none" : 0
    }

    diseases = medical_history.lower().split(' & ')

    total_risk_score = sum(risk_score.get(disease, 0) for disease in diseases)

    max_score = 14
    min_score = 0
    normalized_risk_score = (total_risk_score-min_score)/(max_score-min_score)

    return normalized_risk_score


def preprocess_input(input_dict):
    expected_columns = [
        'age', 'number_of_dependants', 'income_lakhs', 'insurance_plan',
        'genetical_risk', 'normalized_risk_score', 'gender_Male',
        'region_Northwest', 'region_Southeast', 'region_Southwest',
        'marital_status_Unmarried', 'bmi_category_Obesity',
        'bmi_category_Overweight', 'bmi_category_Underweight',
        'smoking_status_Occasional', 'smoking_status_Regular',
        'employment_status_Salaried', 'employment_status_Self-Employed'
    ]

    insurance_plan_encoding = {'Bronze':1,'Silver':2,'Gold':3}
    df = pd.DataFrame(0,columns=expected_columns, index=[0])
    bmi = input_dict['bmi category']

    for Key, value in input_dict.items():
        if Key == 'Gender' and value == 'Male':
            df['gender_Male'] = 1
        elif Key == 'Region':
            if value == 'Northwest':
                df['region_Northwest'] = 1
            elif value == 'Southeast':
                df['region_Southeast'] = 1
            elif value == 'Northeast':
                df['region_Northeast'] = 1
            elif value == 'Southwest':
                df['region_Southwest'] = 1
        elif Key == 'Marital Status' and value == 'Unmarried':
            df['marital_status_Unmarried'] = 1
        elif Key == 'bmi category':
            if value == 'obesity':
                df['bmi_category_Obesity'] = 1
            elif value == 'Overweight':
                df['bmi_category_Overweight'] = 1
            elif value == 'Underweight':
                df['bmi_category_Underweight'] = 1
        elif Key == 'smoking_status':
            if value == 'Occasional':
                df['smoking_status_Occasional'] = 1
            elif value == 'Regular':
                df['smoking_status_Regular'] = 1
        elif Key == 'employment_status':
            if value == 'Self Employed':
                df['employment_status_Self-Employed'] = 1
            elif value == 'Salaried':
                df['employment_status_Self-Employed'] = 1
        elif Key == 'Insurance Plan':
            df['insurance_plan'] = insurance_plan_encoding.get(value,1)
        elif Key == 'Age':
            df['age'] = value
        elif Key == 'number_of_dep':
            df['number_of_dependants'] = value
        elif Key == 'income_lakhs':
            df['income_lakhs'] = value
        elif Key == 'genetical_risk':
            df['genetical_risk'] = value

    df['normalized_risk_score'] = calculate_risk_score(input_dict['medical_history'])

    return  df

def handle_scaling(age,df):
    if age <= 25:
        scaler_object = scaler_young
    else:
        scaler_object = scaler_rest

    cols_to_scale = scaler_object['cols_to_scale']
    scaler = scaler_object['scaler']

    df['income_level'] = None
    df[cols_to_scale] = scaler.transform(df[cols_to_scale])
    df.drop('income_level',axis=1,inplace=True)
    return df

def predict(input_dict):
    input_df = preprocess_input(input_dict)

    if input_dict['Age']<=25:
        prediction = model_young.predict(input_df)
    else:
        prediction = model_rest.predict(input_df)

    return int(prediction)