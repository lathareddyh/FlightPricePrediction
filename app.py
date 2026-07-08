from flask import Flask, render_template, request, jsonify, url_for
import joblib
import numpy as np
import pandas as pd
from datetime import date, datetime
import requests
from config import API_BASE_URL, PORT, DEBUG_MODE

app = Flask(__name__)

# Load Model
model = joblib.load("models/flight_price_model.pkl")

# Load encoder
encoder = joblib.load('models/encoders.pkl')

# Load dataset
flight_data = pd.read_csv("data/flights.csv")

FROM_CITIES = sorted(flight_data['from'].dropna().unique())
TO_CITIES = sorted(flight_data['to'].dropna().unique())
FLIGHT_TYPES = sorted(flight_data['flightType'].dropna().unique())
AGENCIES = sorted(flight_data['agency'].dropna().unique())

# Home page routing
@app.route('/')
def home():

    return render_template(
        'index.html',
        from_cities=FROM_CITIES,
        to_cities=TO_CITIES,
        flight_types=FLIGHT_TYPES,
        agencies=AGENCIES,
        today=date.today().strftime('%Y-%m-%d')
    )


# Receives data from HMTL and converts to JSON
@app.route("/request", methods=["POST"])
def request_prediction():

    journey = pd.to_datetime(request.form["date_of_journey"])
    selected_date = str(journey.month)+'/'+str(journey.day)+'/'+str(journey.year)
    data = {

        "from": request.form["from_city"],
        "to": request.form["to_city"],
        "flightType": request.form["flight_type"],
        "time": float(request.form["time"]),
        "distance": float(request.form["distance"]),
        "agency": request.form["agency"],
        "date_of_journey": request.form["date_of_journey"]
        # "month": int(journey.month),
        # "dayofweek": int(journey.dayofweek),
        # "year": int(journey.year),
        # "day": int(journey.day)

    }

    # response = requests.post(
    #     f"{API_BASE_URL}:{PORT}/predict",
    #     json=data
    # )

    # Generate the full URL for the /predict endpoint
    predict_url = url_for('predict', _external=True)

    response = requests.post(
        predict_url,
        json=data
    )

    prediction = response.json()["prediction"]

    return render_template(
        "index.html",
        prediction_text=f"Estimated Flight Price : ₹ {prediction:,.2f}",

        user_input={
            "from": data["from"],
            "to": data["to"],
            "flightType": data["flightType"],
            "agency": data["agency"],
            "time": data["time"],
            "distance": data["distance"],
            "date": selected_date
        },

        prediction_time=datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),

        from_cities=FROM_CITIES,
        to_cities=TO_CITIES,
        flight_types=FLIGHT_TYPES,
        agencies=AGENCIES
    )

# REST API for flight price prediction
@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    flight_type = data["flightType"].lower()

    flight_type = (
        0 if flight_type == "economy"
        else 1 if flight_type == "premium"
        else 2
    )

    journey = pd.to_datetime(data["date_of_journey"])
    # selected_date = str(journey.month)+'/'+str(journey.day)+'/'+str(journey.year)

    features = pd.DataFrame({

        "from":[data["from"]],
        "to":[data["to"]],
        "flightType":[flight_type],
        "time":[float(data["time"])],
        "distance":[float(data["distance"])],
        "agency":[data["agency"]],
        # "month":[data["month"]],
        # "dayofweek":[data["dayofweek"]],
        # "year":[data["year"]],
        # "day":[data["day"]]
        "month": int(journey.month),
        "dayofweek": int(journey.dayofweek),
        "year": int(journey.year),
        "day": int(journey.day)
    })

    # Encode categorical columns
    for col in ["from", "to", "agency"]:
        features[col] = encoder[col].transform(features[col])

    # Ensure feature order matches training
    features = features[
        [
            "from",
            "to",
            "flightType",
            "time",
            "distance",
            "agency",
            "month",
            "dayofweek",
            "year",
            "day"
        ]
    ]

    prediction = model.predict(features)[0]

    return jsonify({

        "prediction": float(prediction)

    })

if __name__ == '__main__':
    app.run(debug=DEBUG_MODE, host="0.0.0.0", port=PORT)

