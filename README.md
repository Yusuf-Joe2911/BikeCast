# BikeCast — Bike Rental Demand Predictor

## Project Overview

BikeCast is a machine learning application that predicts hourly bike rental demand based on historical rental data, weather conditions, and time-related features.

The project aims to help bike-sharing services estimate demand and improve bike availability planning.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

## Machine Learning Approach

- Learning Type: Supervised Learning
- Problem Type: Regression
- Algorithm: Multiple Linear Regression
- Target Variable: cnt

## Project Workflow

1. Data Understanding
2. Exploratory Data Analysis
3. Data Preprocessing
4. One-Hot Encoding
5. Model Training
6. Model Evaluation
7. Feature Engineering
8. Model Saving
9. Streamlit GUI Integration

## Model Improvement

Hour of day was encoded as a categorical feature to capture different hourly demand patterns while maintaining the Linear Regression algorithm.

## Evaluation Metrics

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

## How to Run

Install the required libraries:

`python -m pip install -r requirements.txt`

Run the application:

`python -m streamlit run app.py`

## Limitations

The model is trained on historical rental data. Predictions are estimates and may not accurately represent future demand or changing real-world conditions.

## About

Developed as a final project for the Quantum AI — Machine Learning & Practical AI course.