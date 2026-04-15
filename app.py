from flask import Flask, render_template, request, redirect, url_for
import pickle
import numpy as np
import pandas as pd
import os
import time
import folium
import json
from geopy.geocoders import Nominatim

app = Flask(__name__)

# Global list to hold prediction history for comparison
prediction_history = []

geolocator = Nominatim(user_agent="heatwave_predictor")
geocode_cache = {}

def get_coordinates(region_name):
    if not region_name or region_name.strip() == '' or region_name.lower() == 'unknown':
        return None
    if region_name in geocode_cache:
        return geocode_cache[region_name]
    try:
        location = geolocator.geocode(region_name, timeout=3)
        if location:
            geocode_cache[region_name] = (location.latitude, location.longitude)
            return (location.latitude, location.longitude)
    except Exception:
        pass
    geocode_cache[region_name] = None
    return None

def generate_interactive_map():
    m = folium.Map(location=[28.6139, 77.2090], zoom_start=10, tiles='CartoDB dark_matter')
    
    try:
        if os.path.exists('Final_Mapping_Data.csv'):
            base_df = pd.read_csv('Final_Mapping_Data.csv')
            for _, row in base_df.iterrows():
                lat = row.get('Latitude')
                lon = row.get('Longitude')
                if pd.notna(lat) and pd.notna(lon):
                    risk = str(row.get('Risk_Level', 'Low'))
                    color = '#ec4899' if 'High' in risk else ('#eab308' if 'Medium' in risk else '#38bdf8')
                    folium.CircleMarker(
                        location=[lat, lon], radius=6, color=color, fill=True, fill_opacity=0.6,
                        popup=f"Historical Risk: {risk}"
                    ).add_to(m)
    except Exception as e:
        print("Map mapping error:", e)

    for item in prediction_history:
        coords = get_coordinates(item['region'])
        if coords:
            risk = item['risk']
            color = 'red' if 'High' in risk else ('orange' if 'Medium' in risk else 'lightblue')
            folium.Marker(
                location=coords,
                popup=folium.Popup(f"<b>{item['region']}</b><br>Risk: {risk}<br>Temp: {item['temp']}", max_width=250),
                icon=folium.Icon(color=color, icon='info-sign')
            ).add_to(m)
            
    m.save('static/map.html')

def get_chart_data():
    chart_data = {
        'age': {'Young': {'Low Risk': 0, 'Medium Risk': 0, 'High Risk': 0},
                'Adult': {'Low Risk': 0, 'Medium Risk': 0, 'High Risk': 0},
                'Senior':{'Low Risk': 0, 'Medium Risk': 0, 'High Risk': 0}},
        'gender': {'Male': {'Low Risk': 0, 'Medium Risk': 0, 'High Risk': 0},
                   'Female': {'Low Risk': 0, 'Medium Risk': 0, 'High Risk': 0}},
        'temp_bins': {'<35°C': {'Low Risk': 0, 'Medium Risk': 0, 'High Risk': 0},
                      '35-40°C': {'Low Risk': 0, 'Medium Risk': 0, 'High Risk': 0},
                      '>40°C': {'Low Risk': 0, 'Medium Risk': 0, 'High Risk': 0}}
    }
    
    for item in prediction_history:
        r = item['risk']
        short_risk = 'High Risk' if 'High' in r else ('Medium Risk' if 'Medium' in r else 'Low Risk')
        
        if item['age'] in chart_data['age']:
            chart_data['age'][item['age']][short_risk] += 1
            
        if item['gender'] in chart_data['gender']:
            chart_data['gender'][item['gender']][short_risk] += 1
            
        try:
            t = float(item['temp'].replace('°C', ''))
            bin_name = '<35°C' if t < 35 else ('35-40°C' if t <= 40 else '>40°C')
            chart_data['temp_bins'][bin_name][short_risk] += 1
        except: pass
        
    return json.dumps(chart_data)

if not os.path.exists('static/map.html'):
    generate_interactive_map()

@app.route('/')
def home():
    generate_interactive_map()
    cache_bust = int(time.time())
    return render_template('index.html', history=prediction_history, chart_data=get_chart_data(), cache_bust=cache_bust)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        region = request.form.get('region', 'Unknown')
        age = int(request.form['age'])
        gender = int(request.form['gender'])
        humidity = int(request.form['humidity'])
        temp = float(request.form['temp'])

        risk_score = temp
        if humidity == 1: risk_score += 1.5
        elif humidity == 2: risk_score += 3.0
        
        if age == 0: risk_score -= 1 # Young 
        elif age == 2: risk_score += 3 # Senior

        if risk_score >= 40:
            result = "High Risk 🚨"
        elif risk_score >= 35:
            result = "Medium Risk ⚠️"
        else:
            result = "Low Risk ✅"

        gender_str = "Female" if gender == 1 else "Male"
        humidity_str = "High" if humidity == 2 else ("Medium" if humidity == 1 else "Low")
        age_str = "Senior" if age == 2 else ("Adult" if age == 1 else "Young")

        prediction_history.insert(0, {
            'region': region,
            'age': age_str,
            'gender': gender_str,
            'humidity': humidity_str,
            'temp': f"{temp}°C",
            'risk': result
        })
        
        generate_interactive_map()
        cache_bust = int(time.time())

        return render_template('index.html', prediction_text=result, history=prediction_history, chart_data=get_chart_data(), cache_bust=cache_bust)

    except Exception as e:
        print("Error:", e)
        cache_bust = int(time.time())
        return render_template('index.html', prediction_text="Error in input 😓", history=prediction_history, chart_data=get_chart_data(), cache_bust=cache_bust)

@app.route('/delete/<int:index>', methods=['POST'])
def delete_history(index):
    try:
        if 0 <= index < len(prediction_history):
            prediction_history.pop(index)
            generate_interactive_map()
    except Exception as e:
        print("Error during deletion:", e)
    return redirect(url_for('home'))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
