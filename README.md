# Heart Disease Risk Prediction

## 📑 TABLE OF CONTENTS
- [OVERVIEW](#overview)
- [DATA SOURCE](#data-source)
- [TOOLS](#tools)
- [DATA PROCESSING](#data-processing)
- [SKILLS DEMONSTRATED](#skills-demonstrated)
- [OBJECTIVES/PROBLEM STATEMENT](#objectivesproblem-statement)
- [DATA ANALYSIS AND VISUALIZATION](#data-analysis-and-visualization)
- [INSIGHTS](#insights)
- [RECOMMENDATIONS](#recommendations)

## OVERVIEW
This project analyzes clinical patient data to predict heart disease risk and delivers those insights through an interactive web dashboard and prediction tool. It was completed as a capstone project for Blossom Academy's data analytics program, covering the full pipeline from raw data to a deployed, public-facing application.

## DATA SOURCE
The dataset contains 918 patient records with 11 clinical features — age, sex, chest pain type, resting blood pressure, cholesterol, fasting blood sugar, resting ECG results, maximum heart rate, exercise-induced angina, oldpeak, and ST slope — plus a target variable indicating the presence of heart disease.

## TOOLS
- **Python** — pandas, NumPy, scikit-learn, matplotlib, seaborn
- **Jupyter Notebook** — data cleaning, EDA, and model development
- **Streamlit** — interactive dashboard and prediction app
- **Plotly** — interactive data visualizations
- **Git & GitHub** — version control and deployment
- **Streamlit Community Cloud** — app hosting
- **Microsoft PowerPoint** — project presentation

## DATA PROCESSING
- Removed 1 row with an invalid resting blood pressure value of 0
- Identified 172 rows with a cholesterol value of 0 as non-random missing data — 88% of those rows belonged to patients with heart disease — and imputed each using the median cholesterol within its own diagnosis group
- One-hot encoded categorical features (sex, chest pain type, resting ECG, exercise angina, ST slope)
- Scaled numeric features using MinMaxScaler
- Split data 85%/15% into training and test sets

## SKILLS DEMONSTRATED
- Exploratory data analysis and data visualization
- Data cleaning and identifying non-random missing data patterns
- Feature engineering and categorical encoding
- Model comparison and selection across multiple algorithms
- Hyperparameter tuning with GridSearchCV and cross-validation
- Model evaluation (accuracy, precision, recall, F1 score, ROC-AUC)
- Dashboard development and deployment
- Data storytelling and presentation design

## OBJECTIVES/PROBLEM STATEMENT
Cardiovascular disease is the leading cause of death worldwide, and much of clinical screening still relies on patients noticing and reporting symptoms. This project set out to test whether clinical measurements alone could predict heart disease risk — including in patients who show no symptoms at all — and to package that model into a tool usable by a non-technical audience.

## DATA ANALYSIS AND VISUALIZATION
Exploratory analysis examined the relationship between each clinical feature and heart disease diagnosis, including chest pain type, ST slope, exercise-induced angina, cholesterol, and blood pressure. These findings were built into a two-page interactive Streamlit dashboard: a filterable overview covering the strongest predictors, and a prediction tool that estimates risk for a hypothetical patient.

## INSIGHTS
- Patients reporting no chest pain at all had the highest heart disease rate (79%) of any chest pain category — heart disease can progress silently, without obvious symptoms
- ST slope, exercise-induced angina, chest pain type, and oldpeak were consistently the strongest predictors across correlation analysis, single-feature testing, and model feature importance
- Missing cholesterol values were not random: 88% of the zero-value rows belonged to patients with heart disease, pointing to a data collection artifact rather than random missingness
- After comparing 7 classification algorithms, Random Forest performed best (~89% test accuracy), ahead of Gradient Boosting, Naive Bayes, Logistic Regression, SVM, KNN, and Decision Tree

## RECOMMENDATIONS
- Symptom-based screening alone is not sufficient; screening should place more weight on objective, stress-test-based measurements such as ST slope, exercise angina, and oldpeak
- Address the dataset's sex imbalance (79% male patients) with more diverse data before drawing broader conclusions
- Treat the model as a decision-support tool that flags patients worth a closer look, not as a replacement for clinical judgment
- Expand the dataset in scope and diversity if this work continues, to improve generalizability
