# 📈 DemandCast
### AI-Powered Demand Forecasting & Inventory Intelligence

DemandCast is an AI-powered retail demand forecasting and inventory intelligence platform designed to help businesses predict product demand, monitor stock levels, and make smarter replenishment decisions.

It combines machine learning, time-series analysis, explainability, and interactive visualizations into a single dashboard.

---

## 🚀 Project Overview

Retail businesses often face two major challenges:

- **Overstocking:** Excess inventory increases storage costs and waste.
- **Understocking:** Insufficient inventory leads to missed sales and dissatisfied customers.

DemandCast addresses these challenges by analyzing historical sales patterns, forecasting future demand, and generating inventory replenishment recommendations.

## ✨ Key Features

- 📊 **Demand Forecasting:** Predicts product demand using machine learning.
- 🤖 **Model Comparison:** Evaluates multiple forecasting approaches.
- 📉 **Prediction Intervals:** Displays 80% empirical prediction ranges.
- 📦 **Inventory Intelligence:** Calculates safety stock, reorder points, and recommended order quantities.
- 🔍 **Explainable AI:** Uses SHAP analysis to understand important prediction features.
- 📈 **Interactive Dashboard:** Presents forecasting and inventory insights through Streamlit and Plotly.

## 🧠 Machine Learning Models

The project evaluates:

| Model | MAE | RMSE | WMAPE |
|---|---:|---:|---:|
| Lag 7 Baseline | 10.8207 | 16.8260 | 35.34% |
| 7-Day Average | 9.6415 | 14.6399 | 31.49% |
| HistGradientBoosting | 8.1662 | 12.5740 | 26.67% |
| XGBoost | 8.1560 | 12.5176 | 26.64% |
| LSTM | 9.6141 | 15.3951 | 31.40% |

**Best-performing model: XGBoost**

XGBoost achieved a W
