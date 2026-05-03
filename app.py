from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

API_ENDPOINT = "https://api.weatherapi.com/v1/forecast.json"
API_KEY = "43cca7c5d121468691c155148253110"  # keep this private!

@app.route('/forecast', methods=['POST'])
def get_weather_forecast():
    data = request.get_json()
    location = data.get('location', '')
    days = data.get('days', 5)

    params = {
        "key": API_KEY,
        "q": location,
        "days": days,
        "aqi": "no",
        "alerts": "no"
    }

    try:
        response = requests.get(API_ENDPOINT, params=params)
        response.raise_for_status()
        weather_data = response.json()

        result = {
            "location": weather_data['location']['name'],
            "country": weather_data['location']['country'],
            "forecast": [
                {
                    "date": day['date'],
                    "condition": day['day']['condition']['text'],
                    "temp_min": day['day']['mintemp_c'],
                    "temp_max": day['day']['maxtemp_c']
                }
                for day in weather_data['forecast']['forecastday']
            ]
        }
        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)