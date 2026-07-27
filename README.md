# Heart Disease Predictor + Dashboard

A Streamlit app with two pages:
- **app.py** — prediction form (KNN model)
- **pages/1_Dashboard.py** — interactive EDA dashboard exploring the dataset

## Files
```
heart_disease_app/
├── Dashboard.py                 # main entry point — dashboard (shows as "Dashboard" in sidebar)
├── model_utils.py               # shared data loading + model training
├── labels.py                    # human-readable label mappings for display
├── heart_disease_cleaned.csv    # your cleaned dataset (bundled with the app)
├── requirements.txt
└── pages/
    └── 1_Predict.py             # prediction form page
```

## 1. Run it locally first

```bash
cd heart_disease_app
pip install -r requirements.txt
streamlit run Dashboard.py
```

This opens the app in your browser at `http://localhost:8501`. Confirm both pages work
(you'll see "Dashboard" in the left sidebar automatically — Streamlit auto-detects the
`pages/` folder) before deploying.

## 2. Push to GitHub

Create a new repo (can be the same repo as your capstone, or a separate one) and push
this folder's contents to it. Streamlit Cloud deploys directly from a GitHub repo, so
this needs to be public (or connected via your GitHub account if private).

```bash
git init
git add .
git commit -m "Heart disease predictor + dashboard"
git remote add origin <your-repo-url>
git push -u origin main
```

## 3. Deploy on Streamlit Community Cloud (free)

1. Go to https://share.streamlit.io and sign in with GitHub
2. Click "New app"
3. Select your repo, branch, and set the main file path to `Dashboard.py`
4. Click "Deploy"

It'll install `requirements.txt` and launch automatically. You'll get a public URL
like `https://your-app-name.streamlit.app` you can share with evaluators.

## Notes / things to double check before you present this

- **`model_utils.py` currently retrains the model on app startup** using the same
  feature set and hyperparameters from your notebook (`FEATURES` and `BEST_PARAMS` at
  the top of the file). Update those two variables if your final chosen features or
  `knn_grid.best_params_` differ from what's there now.
- If you'd rather ship your *exact* notebook-trained model instead of retraining on
  deploy, save it with `joblib.dump(knn, "knn_model.pkl")` and `joblib.dump(scaler,
  "scaler.pkl")` in your notebook, upload both `.pkl` files alongside `app.py`, and
  swap `train_model()` in `model_utils.py` for a `joblib.load()` of those files.
- The prediction form currently only asks for the 4 features the model was trained on
  (Oldpeak, ExerciseAngina, ST_Slope). If you add more features to your final model,
  add matching input widgets in `app.py`.
