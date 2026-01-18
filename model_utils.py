import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib
import os

# Synthetic Data Generation for "Training" the Demo Model
# In a real scenario, this would be loaded from a CSV.
def generate_synthetic_data():
    # Crops and their typical approximate conditions
    # N, P, K, Temp, Humidity, pH, Rainfall
    data = {
        'rice': [90, 42, 43, 24, 82, 6.5, 250],
        'maize': [80, 40, 20, 22, 60, 6.5, 80],
        'chickpea': [40, 60, 80, 19, 18, 7.0, 70],
        'kidneybeans': [20, 60, 20, 20, 20, 5.7, 100],
        'pigeonpeas': [20, 60, 20, 28, 50, 5.7, 100],
        'mothbeans': [20, 40, 20, 28, 50, 6.5, 40],
        'mungbean': [20, 40, 20, 28, 60, 6.5, 40],
        'blackgram': [40, 60, 20, 28, 65, 7.0, 65],
        'lentil': [20, 60, 20, 20, 18, 6.5, 45],
        'pomegranate': [20, 10, 40, 22, 20, 6.5, 100],
        'banana': [100, 75, 50, 27, 80, 6.0, 100],
        'mango': [20, 20, 30, 30, 50, 6.0, 95],
        'grapes': [20, 120, 200, 23, 80, 6.0, 65],
        'watermelon': [100, 10, 50, 26, 85, 6.5, 50],
        'muskmelon': [100, 10, 50, 28, 85, 6.5, 50],
        'apple': [20, 120, 200, 22, 90, 6.0, 110],
        'orange': [20, 10, 10, 25, 85, 6.5, 110],
        'papaya': [50, 50, 50, 30, 90, 6.5, 150],
        'coconut': [20, 10, 30, 27, 95, 6.0, 150],
        'cotton': [120, 40, 20, 25, 40, 7.0, 80],
        'jute': [80, 40, 40, 25, 80, 7.0, 180],
        'coffee': [100, 20, 30, 24, 60, 6.5, 150]
    }
    
    X = []
    y = []
    
    # Generate variations to create a dataset
    np.random.seed(42)
    for crop, conditions in data.items():
        for _ in range(50): # Generate 50 samples per crop
            # Add some noise/randomness
            noise = np.random.normal(0, 5, 7) # Variance
            sample = np.array(conditions) + noise
            X.append(sample)
            y.append(crop)
            
    return np.array(X), np.array(y)

@st.cache_resource
def load_model():
    """
    Trains/Loads a Random Forest Classifier.
    """
    try:
        # Check if we already have a saved model to save time (optional)
        # For this demo, we can just retrain instantly as RF is fast.
        
        X, y = generate_synthetic_data()
        
        clf = RandomForestClassifier(n_estimators=20, random_state=42)
        clf.fit(X, y)
        
        return clf
    except Exception as e:
        return None

def predict_crop(clf, data):
    """
    Args:
        clf: Trained sklearn model.
        data (dict): {'N':.., 'P':.., ...}
    """
    if clf is None:
        return "Model Loading Failed", 0.0

    # Ensure order matches training data: N, P, K, Temp, Humidity, pH, Rainfall
    input_vector = np.array([[
        data['N'], data['P'], data['K'], 
        data['Temperature'], data['Humidity'], 
        data['pH'], data['Rainfall']
    ]])
    
    try:
        prediction = clf.predict(input_vector)[0]
        # Get confidence score
        probas = clf.predict_proba(input_vector)
        score = np.max(probas)
        
        return prediction, score
    except Exception as e:
        return str(e), 0.0
