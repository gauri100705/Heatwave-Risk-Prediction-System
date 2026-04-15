# Heatwaves Preparedness, Precaution System

This is a machine learning-based project that predicts heatwave risk based on survey data such as age, gender, humidity, and temperature. The project features a Flask web application, interactive maps, and visual survey insights.

## Project Structure
- `app.py`: The main Flask server application.
- `model.pkl`: A pre-trained Logistic Regression model to predict heatwave risk.
- `Untitled.ipynb`: The Jupyter Notebook containing the data exploration, model training, and visualization code.
- `templates/`: Contains HTML files specifically `index.html` for the user interface.
- `static/`: Stores CSS (`style.css`), images, and other static assets.

## Prerequisites
- Python 3.8+ installed on your system.

## Setup Instructions (Compilation / Installation)

1. **Open your terminal** and navigate to your project directory.
   ```bash
   cd /Users/devanshgupta/Desktop/Project
   ```

2. **Create a virtual environment (Recommended)**
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment**
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. **Install the required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Execution Instructions

1. **Start the Flask Application**
   Make sure you are in the project folder with your virtual environment activated, then run:
   ```bash
   python3 app.py
   ```

2. **Access the Web Interface**
   Open your preferred web browser and navigate to:
   [http://127.0.0.1:5000](http://127.0.0.1:5000)

3. **Use the Application**
   - Fill in the form fields (Age Group, Gender, Humidity level, Temperature).
   - Click "**Predict Risk**". The system will process your input using the `model.pkl` machine learning model and instantly show whether the risk is "**High Risk ⚠️**" or "**Low Risk ✅**".

## Exploring Data & Model Training
To explore the dataset and see how the model was created:
1. Ensure jupyter is installed (included in `requirements.txt`).
2. Run `jupyter notebook` in your terminal.
3. Open `Untitled.ipynb` from the notebook tree to review the EDA (Exploratory Data Analysis) and ML model pipeline.
