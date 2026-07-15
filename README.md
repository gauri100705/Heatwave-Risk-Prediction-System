## Heatwaves Preparedness & Precaution System

## Project Overview

The Heatwaves Preparedness & Precaution System is a machine learning-based web application that predicts the risk of heatwaves based on user-provided information such as Age Group, Gender, Humidity, and Temperature. The system uses a pre-trained Logistic Regression model to classify whether a user is at High Risk or Low Risk of heatwave exposure.

The project is developed using Python, Flask, and Scikit-learn, providing a simple and user-friendly interface for instant predictions. It also includes data analysis and visualization performed using Jupyter Notebook.

## Features

Predicts heatwave risk using a Machine Learning model.
User-friendly Flask web interface.
Instant prediction of High Risk or Low Risk.
Data visualization and exploratory analysis.
Responsive and easy-to-use interface.

## Technologies Used

Python
Flask
Scikit-learn
Pandas
NumPy
Matplotlib
HTML
CSS

## Project Structure

Heatwaves-Preparedness-Precaution-System

├── app.py                  # Main Flask application


├── model.pkl               # Pre-trained Logistic Regression model


├── Heatwave_Model.ipynb    # Data preprocessing, EDA, model training & visualization


├── templates/
│   └── index.html          # User Interface


├── static/
│   ├── style.css           # Stylesheet
│   └── images/             # Images and other static assets


└── README.md

## How To Use

1. Open the deployed web application.
2. Enter the required details:
    Age Group
    Gender
    Humidity
    Temperature
3. Click Predict Risk.
4. The application will display the prediction as:
    High Risk ⚠️
    Low Risk ✅

## Machine Learning Model

1. Algorithm: Logistic Regression
2. Task: Binary Classification
3. Input Features: Age Group, Gender, Humidity, Temperature
4. Output: High Risk / Low Risk

## Future Enhancements

Integration of real-time weather data.
Location-based heatwave prediction.
Advanced machine learning models for improved accuracy.
Interactive dashboards with additional analytics.
