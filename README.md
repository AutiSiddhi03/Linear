# Draft-a-House: House Price Estimator

A Flask web app that predicts house prices with a scikit-learn Linear Regression model. A blueprint-style drawing of the house changes as you move the sliders.

## Features

- Price estimate that updates as you change the inputs
- Live SVG drawing of the house (size, bedrooms, bathrooms, garage, lot)
- Breakdown of how each input moves the price compared with a typical house
- Save one estimate and compare another against it
- Single-column layout on small screens

## Tech stack

- **Backend:** Python 3.12, Flask, Gunicorn
- **Model:** scikit-learn 1.6.1 (LinearRegression), NumPy, pandas
- **Frontend:** HTML, CSS, JavaScript, SVG

## Project structure

```
house_app/
├── app.py              # Flask server and prediction API
├── linear.pkl          # Trained model
├── requirements.txt    # Dependencies
├── .python-version     # Python version for deployment
├── README.md
└── templates/
    └── index.html      # Frontend
```

## Run locally

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Model inputs

| Field | Description | Accepted range |
|---|---|---|
| `Square_Footage` | Living area in sq ft | 500 to 5000 |
| `Num_Bedrooms` | Number of bedrooms | 1 to 5 |
| `Num_Bathrooms` | Number of bathrooms | 1 to 3 |
| `Year_Built` | Construction year | 1950 to 2022 |
| `Lot_Size` | Lot size in acres | 0.5 to 5 |
| `Garage_Size` | Cars the garage holds | 0 to 2 |
| `Neighborhood_Quality` | Neighbourhood rating | 1 to 10 |

The ranges and units are assumptions set in the app. They are not stored in the model file.

## API

`POST /predict`

Request:

```json
{
  "Square_Footage": 2500,
  "Num_Bedrooms": 3,
  "Num_Bathrooms": 2,
  "Year_Built": 1986,
  "Lot_Size": 2.5,
  "Garage_Size": 1,
  "Neighborhood_Quality": 5
}
```

Response (price rounded here):

```json
{
  "price": 551407.46,
  "parts": { "Square_Footage": 0.0, "Num_Bedrooms": 0.0, "...": 0.0 }
}
```

`parts` is the effect of each input compared with the typical house above, so all values are zero for this request. Missing or out-of-range inputs return status 400 with an `error` message.

## Deploy on Render

1. Push the project folder to a GitHub repository.
2. On Render, create a new **Web Service** and connect the repository.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`

## Limitations

- Model accuracy (R², error) has not been measured in this project.
- Location is not an input.
- Estimates are for learning and demonstration, not real valuations.
- Only load pickle files from sources you trust, because loading one can run code.

## Future improvements

- Show R², average error and a price range
- Compare with Ridge, Random Forest and XGBoost
- Add location and retrain
- Add an EMI calculator, PDF report and estimate history
