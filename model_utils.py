"""
Shared data loading, preprocessing, and model training utilities.
Used by Dashboard.py and pages/1_Predict.py (prediction form).
"""

import pandas as pd
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.ensemble import RandomForestClassifier

# Full feature set (all columns after one-hot encoding, target excluded).
FEATURES = [
    "Age",
    "RestingBP",
    "Cholesterol",
    "FastingBS",
    "MaxHR",
    "Oldpeak",
    "Sex_M",
    "ChestPainType_ATA",
    "ChestPainType_NAP",
    "ChestPainType_TA",
    "RestingECG_Normal",
    "RestingECG_ST",
    "ExerciseAngina_Y",
    "ST_Slope_Flat",
    "ST_Slope_Up",
]

# Best hyperparameters, from GridSearchCV comparing multiple models on your notebook's data.
# Random Forest was selected as the best performer (89.13% test accuracy),
# outperforming KNN, Logistic Regression, SVM, Naive Bayes, and Decision Tree.
BEST_PARAMS = {"max_depth": 15, "min_samples_split": 5, "n_estimators": 300}

RANDOM_STATE = 417


@st.cache_data
def load_data():
    """Load the cleaned dataset once per session."""
    df = pd.read_csv("heart_disease_cleaned.csv")
    if "Unnamed: 0" in df.columns:
        df = df.drop(columns=["Unnamed: 0"])
    return df


@st.cache_resource
def train_model():
    """
    Train (once, cached) the Random Forest model using the same pipeline you used in your
    notebook: one-hot encode categoricals, split, scale, fit.

    NOTE: this trains fresh on every deploy for reproducibility/simplicity.
    If you'd rather ship your exact notebook-trained model, replace this
    function with a joblib.load() of a .pkl file you upload alongside the app.
    """
    df = load_data()
    df_encoded = pd.get_dummies(df, drop_first=True)

    X = df_encoded.drop(columns=["HeartDisease"])
    y = df_encoded["HeartDisease"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.15, random_state=RANDOM_STATE, stratify=y
    )

    scaler = MinMaxScaler()
    X_train_scaled = scaler.fit_transform(X_train[FEATURES])
    X_test_scaled = scaler.transform(X_test[FEATURES])

    model = RandomForestClassifier(random_state=RANDOM_STATE, **BEST_PARAMS)
    model.fit(X_train_scaled, y_train)

    test_accuracy = model.score(X_test_scaled, y_test)

    feature_importances = pd.Series(
        model.feature_importances_, index=FEATURES
    ).sort_values(ascending=False)

    return {
        "model": model,
        "scaler": scaler,
        "features": FEATURES,
        "test_accuracy": test_accuracy,
        "columns_after_encoding": X.columns.tolist(),
        "feature_importances": feature_importances,
    }
