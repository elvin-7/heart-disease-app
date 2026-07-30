import streamlit as st
from model_utils import train_model

st.set_page_config(page_title="Predict | Heart Disease", page_icon="❤️", layout="centered")

st.title("❤️ Heart Disease Risk Predictor")
st.write(
    "This tool estimates heart disease risk using a Random Forest model "
    "trained on the dataset explored in the **Dashboard** page."
)

bundle = train_model()
model = bundle["model"]
scaler = bundle["scaler"]

st.caption(f"Model test accuracy: **{bundle['test_accuracy']*100:.2f}%** (Random Forest, {model.n_estimators} trees)")

st.divider()
st.subheader("Enter patient information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=18, max_value=100, value=50)
    sex = st.radio("Sex", options=["Male", "Female"], horizontal=True)
    resting_bp = st.number_input("Resting Blood Pressure (mmHg)", min_value=60, max_value=220, value=130)
    cholesterol = st.number_input("Cholesterol (mg/dL)", min_value=80, max_value=650, value=220)
    fasting_bs = st.radio("Fasting Blood Sugar above 120 mg/dL?", options=["No", "Yes"], horizontal=True)
    max_hr = st.number_input("Max Heart Rate during exercise", min_value=60, max_value=210, value=140)

with col2:
    chest_pain = st.selectbox(
        "Chest Pain Type",
        options=["No Chest Pain", "Typical Chest Pain", "Atypical Chest Pain", "Non-Heart-Related Chest Pain"],
    )
    resting_ecg = st.selectbox(
        "Resting Heart Signal (ECG) Result",
        options=["Normal", "Heart Signal Abnormality", "Enlarged Heart Muscle"],
    )
    exercise_angina = st.radio("Chest pain during exercise?", options=["No", "Yes"], horizontal=True)
    oldpeak = st.number_input(
        "Heart Strain Score (Oldpeak)",
        min_value=-3.0, max_value=7.0, value=0.0, step=0.1,
        help="How much extra strain shows up on the heart's electrical signal during exercise, compared to at rest.",
    )
    st_slope = st.selectbox(
        "Heart signal slope during exercise",
        options=["Upward (typical/healthy)", "Flat", "Downward"],
    )

# ---- Map friendly inputs back to the encoded features the model expects ----
sex_m = 1 if sex == "Male" else 0
fasting_bs_val = 1 if fasting_bs == "Yes" else 0
exercise_angina_y = 1 if exercise_angina == "Yes" else 0

chest_pain_ata = 1 if chest_pain == "Atypical Chest Pain" else 0
chest_pain_nap = 1 if chest_pain == "Non-Heart-Related Chest Pain" else 0
chest_pain_ta = 1 if chest_pain == "Typical Chest Pain" else 0
# "No Chest Pain" (ASY) is the dropped baseline category — all three flags stay 0

resting_ecg_normal = 1 if resting_ecg == "Normal" else 0
resting_ecg_st = 1 if resting_ecg == "Heart Signal Abnormality" else 0
# "Enlarged Heart Muscle" (LVH) is the dropped baseline category

st_slope_flat = 1 if st_slope == "Flat" else 0
st_slope_up = 1 if st_slope.startswith("Upward") else 0
# "Downward" is the dropped baseline category

# Must match the FEATURES order in model_utils.py exactly
input_row = [[
    age, resting_bp, cholesterol, fasting_bs_val, max_hr, oldpeak, sex_m,
    chest_pain_ata, chest_pain_nap, chest_pain_ta,
    resting_ecg_normal, resting_ecg_st,
    exercise_angina_y, st_slope_flat, st_slope_up,
]]

st.divider()

if st.button("Predict", type="primary", use_container_width=True):
    input_scaled = scaler.transform(input_row)
    prediction = model.predict(input_scaled)[0]
    probability = model.predict_proba(input_scaled)[0][1]

    if prediction == 1:
        st.error(f"⚠️ Elevated risk indicators present — estimated probability: {probability*100:.1f}%")
    else:
        st.success(f"✅ Low risk indicators — estimated probability: {probability*100:.1f}%")

    st.caption(
        "This is a Random Forest model trained on a public research dataset for a class capstone project. "
        "It is not a medical diagnostic tool and should not be used for real clinical decisions."
    )

st.sidebar.info("Use the **Dashboard** page (left) to explore patterns in the data.")
