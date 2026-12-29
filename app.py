
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Diabetes Prediction System",
    page_icon="🩺",
    layout="centered"
)

st.title("Diabetes Prediction System")

st.write(
    "Enter the medical measurements below "
    "to predict the diabetes outcome."
)

@st.cache_resource
def load_model():
    return joblib.load("diabetes_prediction_model.pkl")

import sklearn

st.write("Scikit-learn version:", sklearn.__version__)

imputer = model.named_steps["imputer"]

st.write("Imputer has _fill_dtype:", hasattr(imputer, "_fill_dtype"))
st.write("Imputer fitted attributes:", imputer.__dict__)
model = load_model()

st.subheader("Patient Information")

pregnancies = st.number_input(
    "Pregnancies",
    min_value=0,
    max_value=20,
    value=1
)

glucose = st.number_input(
    "Glucose",
    min_value=1,
    value=120
)

blood_pressure = st.number_input(
    "Blood Pressure",
    min_value=1,
    value=70
)

skin_thickness = st.number_input(
    "Skin Thickness",
    min_value=1,
    value=20
)

insulin = st.number_input(
    "Insulin",
    min_value=1,
    value=80
)

bmi = st.number_input(
    "BMI",
    min_value=1.0,
    value=25.0
)

diabetes_pedigree = st.number_input(
    "Diabetes Pedigree Function",
    min_value=0.0,
    value=0.5
)

age = st.number_input(
    "Age",
    min_value=1,
    max_value=120,
    value=30
)

if st.button("Predict Diabetes"):

    input_data = pd.DataFrame(
        [[
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            diabetes_pedigree,
            age
        ]],
        columns=[
            'Pregnancies',
            'Glucose',
            'BloodPressure',
            'SkinThickness',
            'Insulin',
            'BMI',
            'DiabetesPedigreeFunction',
            'Age'
        ]
    )

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0][1]

    if prediction == 1:

        st.error("Prediction: Diabetes Positive")

    else:

        st.success("Prediction: Diabetes Negative")

    st.write(
        f"Model-estimated probability of diabetes: "
        f"{probability * 100:.2f}%"
    )

    st.warning(
        "This application is an educational ML project, "
        "not a medical diagnostic tool."
    )
