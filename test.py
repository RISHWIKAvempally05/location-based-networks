import pickle
import numpy as np

try:
    with open('backend/models/latency 1.pkl', 'rb') as f:
        model = pickle.load(f)
    print("Prediction:", model.predict([[10, 20.0, 50.0, 1, 0, 0, 0]]))
except Exception as e:
    print("Error:", e)
