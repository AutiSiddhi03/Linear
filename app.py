import math, pickle
from pathlib import Path
import pandas as pd
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
with open(Path(__file__).with_name("linear.pkl"), "rb") as f:
    model = pickle.load(f)

# name: (min, max, typical)
LIMITS = {"Square_Footage": (500, 5000, 2500), "Num_Bedrooms": (1, 5, 3),
          "Num_Bathrooms": (1, 3, 2), "Year_Built": (1950, 2022, 1986),
          "Lot_Size": (0.5, 5, 2.5), "Garage_Size": (0, 2, 1),
          "Neighborhood_Quality": (1, 10, 5)}

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/predict")
def predict():
    data = request.get_json(silent=True) or {}
    try:
        row = {k: float(data[k]) for k in model.feature_names_in_}
    except (KeyError, TypeError, ValueError):
        return jsonify(error="Fill in all seven details with numbers."), 400
    for k, v in row.items():
        lo, hi, _ = LIMITS[k]
        if not math.isfinite(v) or not lo <= v <= hi:
            return jsonify(error=f"{k} must be between {lo} and {hi}."), 400
    price = float(model.predict(pd.DataFrame([row]))[0])
    # exact for linear models: effect of each input compared with a typical house
    parts = {k: float(c) * (row[k] - LIMITS[k][2])
             for k, c in zip(model.feature_names_in_, model.coef_)}
    return jsonify(price=price, parts=parts)

if __name__ == "__main__":
    app.run(debug=False)
