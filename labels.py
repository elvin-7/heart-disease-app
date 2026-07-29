"""
Human-readable label mappings, used only for DISPLAY on the dashboard.
The underlying model always trains on the original coded values (ASY, ATA, etc.)
— these mappings never touch the data used for prediction, only what's shown
in charts for a non-technical audience.
"""

CHEST_PAIN_LABELS = {
    "ASY": "No Chest Pain",
    "ATA": "Atypical Chest Pain",
    "NAP": "Non-Heart-Related Chest Pain",
    "TA": "Typical Chest Pain",
}

RESTING_ECG_LABELS = {
    "Normal": "Normal",
    "ST": "Heart Signal Abnormality",
    "LVH": "Enlarged Heart Muscle",
}

EXERCISE_ANGINA_LABELS = {
    "Y": "Yes",
    "N": "No",
}

SEX_LABELS = {
    "M": "Male",
    "F": "Female",
}

ST_SLOPE_LABELS = {
    "Up": "Upward Slope (typical/healthy pattern)",
    "Flat": "Flat Slope",
    "Down": "Downward Slope",
}

HEART_DISEASE_LABELS = {
    0: "No Heart Disease",
    1: "Heart Disease",
}

HEART_DISEASE_COLORS = {
    "No Heart Disease": "#636efa", 
    "Heart Disease": "#19d3f3",     
}

FASTING_BS_LABELS = {
    0: "Normal",
    1: "Pre-diabetic / Diabetic",
}

BLOOD_PRESSURE_CATEGORY_ORDER = ["Normal (<120)", "Elevated (120\u2013129)", "Hypertension (130+)"]

# Friendly display names for the numeric feature dropdown
NUMERIC_FEATURE_LABELS = {
    "Age": "Age",
    "RestingBP": "Resting Blood Pressure",
    "Cholesterol": "Cholesterol Level",
    "MaxHR": "Max Heart Rate (during exercise)",
    "Oldpeak": "Heart Strain Score (Oldpeak)",
}

# Friendly display names for the categorical feature dropdown
CATEGORICAL_FEATURE_LABELS = {
    "ChestPainType": "Chest Pain Type",
    "ST_Slope": "Heart Signal Slope During Exercise",
    "ExerciseAngina": "Chest Pain During Exercise",
    "Sex": "Sex",
    "RestingECG": "Resting Heart Signal (ECG) Result",
}


def apply_display_labels(df):
    """Return a COPY of df with human-readable labels for display purposes only."""
    import pandas as pd

    display_df = df.copy()
    display_df["ChestPainType"] = display_df["ChestPainType"].map(CHEST_PAIN_LABELS)
    display_df["RestingECG"] = display_df["RestingECG"].map(RESTING_ECG_LABELS)
    display_df["ExerciseAngina"] = display_df["ExerciseAngina"].map(EXERCISE_ANGINA_LABELS)
    display_df["Sex"] = display_df["Sex"].map(SEX_LABELS)
    display_df["ST_Slope"] = display_df["ST_Slope"].map(ST_SLOPE_LABELS)
    display_df["HeartDisease"] = display_df["HeartDisease"].map(HEART_DISEASE_LABELS)
    display_df["FastingBS_Label"] = display_df["FastingBS"].map(FASTING_BS_LABELS)
    display_df["BloodPressureCategory"] = pd.cut(
        df["RestingBP"],
        bins=[-float("inf"), 119, 129, float("inf")],
        labels=BLOOD_PRESSURE_CATEGORY_ORDER,
    )
    return display_df
