# Heart Disease Risk Prediction

## 📑 TABLE OF CONTENTS
- [OVERVIEW](#overview)
- [DATA SOURCE](#data-source)
   * [Attribute Information](#attribute-information)
- [TOOLS](#tools)
- [DATA PROCESSING](#data-processing)
- [SKILLS DEMONSTRATED](#skills-demonstrated)
- [OBJECTIVES/PROBLEM STATEMENT](#objectivesproblem-statement)
- [DATA ANALYSIS AND VISUALIZATION](#data-analysis-and-visualization)
- [INSIGHTS](#insights)
- [RECOMMENDATIONS](#recommendations)

## OVERVIEW
This project analyzes clinical patient data to predict heart disease risk and delivers those insights through an interactive web dashboard and prediction tool. It was completed as a capstone project for Blossom Academy's data analytics program, covering the full pipeline from raw data to a deployed, public-facing application.

The app can be accessed [here.](https://cardio--check.streamlit.app/)

## DATA SOURCE
This dataset was created by combining different datasets. In this dataset, 5 heart datasets are combined over 11 common features which makes it the largest heart disease dataset available so far for research purposes. The five datasets used for its curation are:

- Cleveland: 303 observations
- Hungarian: 294 observations
- Switzerland: 123 observations
- Long Beach VA: 200 observations
- Stalog (Heart) Data Set: 270 observations

Total: 1190 observations

Duplicated: 272 observations

Final dataset: 918 observations

### Attribute Information
1. Age: age of the patient [years]
2. Sex: sex of the patient [M: Male, F: Female]
3. ChestPainType: chest pain type [TA: Typical Angina, ATA: Atypical Angina, NAP: Non-Anginal Pain, ASY: Asymptomatic]
4. RestingBP: resting blood pressure [mm Hg]
5. Cholesterol: serum cholesterol [mm/dl]
6. FastingBS: fasting blood sugar [1: if FastingBS > 120 mg/dl, 0: otherwise]
7. RestingECG: resting electrocardiogram results [Normal: Normal, ST: having ST-T wave abnormality (T wave inversions and/or ST elevation or depression of > 0.05 mV), LVH: showing probable or definite left ventricular hypertrophy by Estes' criteria]
8. MaxHR: maximum heart rate achieved [Numeric value between 60 and 202]
9. ExerciseAngina: exercise-induced angina [Y: Yes, N: No]
10. Oldpeak: oldpeak = ST [Numeric value measured in depression]
11. ST_Slope: the slope of the peak exercise ST segment [Up: upsloping, Flat: flat, Down: downsloping]
12. HeartDisease: output class [1: heart disease, 0: Normal]

## TOOLS
- **Python** —> pandas, NumPy, scikit-learn, matplotlib, seaborn
- **Jupyter Notebook** —> data cleaning, EDA, and model development
- **Streamlit** —> interactive dashboard and prediction app
- **Plotly** —> interactive data visualizations
- **Git & GitHub** —> version control and deployment
- **Streamlit Community Cloud** —> app hosting
- **Microsoft PowerPoint** —> project presentation

## DATA PROCESSING
- Removed 1 row with an invalid resting blood pressure value of 0
- Identified 172 rows with a cholesterol value of 0 as non-random missing data. 88% of those rows belonged to patients with heart disease and imputed each using the median cholesterol within its own diagnosis group
- One-hot encoded categorical features (sex, chest pain type, resting ECG, exercise angina, ST slope)
- Scaled numeric features using MinMaxScaler
- Split data 85%/15% into training and test sets

## SKILLS DEMONSTRATED
- Exploratory data analysis and data visualization
- Data cleaning and identifying non-random missing data patterns
- Feature engineering and categorical encoding
- Model comparison and selection across multiple algorithms
- Hyperparameter tuning with GridSearchCV and cross-validation
- Model evaluation
- Dashboard development and deployment
- Data storytelling and presentation design

## OBJECTIVES/PROBLEM STATEMENT
Cardiovascular disease is the leading cause of death worldwide, and much of clinical screening still relies on patients noticing and reporting symptoms. This project set out to test whether clinical measurements alone could predict heart disease risk including in patients who show no symptoms at all and to package that model into a tool usable by a non-technical audience.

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
