import sys
import json
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import random

# Synthetic Data Logic (Same as before)
def generate_synthetic_data():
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
    
    np.random.seed(42)
    for crop, conditions in data.items():
        for _ in range(50):
            noise = np.random.normal(0, 5, 7)
            sample = np.array(conditions) + noise
            X.append(sample)
            y.append(crop)
            
    return np.array(X), np.array(y)

def train_and_predict(input_data):
    try:
        # 1. Train Model (Fast enough to do on-the-fly for demo)
        X, y = generate_synthetic_data()
        clf = RandomForestClassifier(n_estimators=20, random_state=42)
        clf.fit(X, y)
        
        # 2. Predict
        # Order: N, P, K, Temp, Humidity, pH, Rainfall
        features = [
            input_data.get('N'),
            input_data.get('P'),
            input_data.get('K'),
            input_data.get('Temperature'),
            input_data.get('Humidity'),
            input_data.get('pH'),
            input_data.get('Rainfall')
        ]
        
        # Validate inputs
        if None in features:
            return {"error": "Missing input features"}

        input_vector = np.array([features])
        prediction = clf.predict(input_vector)[0]
        probas = clf.predict_proba(input_vector)
        score = np.max(probas)
        
        return {
            "crop": prediction,
            "confidence": float(score)
        }
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    # Read JSON from stdin or arguments
    try:
        # Expecting arguments passed as JSON string in first arg or individually
        # For simplicity, let's parse raw JSON from arg 1
        if len(sys.argv) > 1:
            raw_input = sys.argv[1]
            input_data = json.loads(raw_input)
            result = train_and_predict(input_data)
            print(json.dumps(result))
        else:
            print(json.dumps({"error": "No input data provided"}))
    except Exception as e:
        print(json.dumps({"error": str(e)}))
