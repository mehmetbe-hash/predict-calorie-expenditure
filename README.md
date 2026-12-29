---
title: Predict Calorie Expenditure
emoji: 🔥
colorFrom: red
colorTo: yellow
sdk: streamlit
app_file: app.py
pinned: false
---

# Predict Calorie Expenditure

Interactive Streamlit app for the Kaggle **Predict Calorie Expenditure** regression task using `HistGradientBoostingRegressor`.

## Model Summary
- **Validation R²:** ~0.9963
- **Validation RMSE:** ~3.81
- **Validation RMSLE:** ~0.0715
- **Top Drivers:** `Duration`, `Heart_Rate`, `Age`

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py