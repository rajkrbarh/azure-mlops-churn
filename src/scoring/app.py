# Simple Flask scoring webapp for serving the churn model
from flask import Flask, request, jsonify
import joblib, os
import numpy as np
import pandas as pd

app = Flask(__name__)
MODEL_PATH = os.environ.get('MODEL_PATH','model/model.pkl')
model = joblib.load(MODEL_PATH)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status':'healthy'})

@app.route('/predict', methods=['POST'])
def predict():
    payload = request.get_json(force=True)
    # expect payload to be a list of feature dicts or a 2D array
    if isinstance(payload, dict):
        df = pd.DataFrame([payload])
    else:
        df = pd.DataFrame(payload)
    preds = model.predict(df)
    return jsonify({'predictions': preds.tolist()})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
