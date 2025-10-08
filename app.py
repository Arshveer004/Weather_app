from flask import Flask, render_template, request
from dotenv import load_dotenv
import os
import requests

# load .env
load_dotenv()
API_KEY = os.getenv("WEATHER_API_KEY")
UNIT = os.getenv("UNIT") or "metric"
DEFAULT_CITY = os.getenv("DEFAULT_CITY") or "Delhi,IN"

app = Flask(__name__)

def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"    # ← put API endpoint here, e.g. "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,        # ← use the city variable
        "appid":API_KEY,    # ← API_KEY
        "units": UNIT    # ← UNIT
    }
    resp = requests.get(url, params=params, timeout=10)  # fill params
    if resp.status_code != 200:
        return None, resp.json().get("message", "API error")
    data = resp.json()

    # parse the fields we want
    weather = {
        "city": data.get("name", "Unknown"),
        "temp": round(data["main"]["temp"], 1),
        "feels_like": round(data["main"].get("feels_like", 0), 1),
        "humidity": data["main"].get("humidity"),
        "condition": data["weather"][0]["description"].title(),
        "wind": data["wind"].get("speed")
    }
    return weather, None

@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    weather = None
    if request.method == "POST":
        city_input = request.form.get("city")
        city = city_input.strip() if city_input else DEFAULT_CITY
        weather, error = get_weather(city)
    return render_template("index.html", weather=weather, error=error)

if __name__ == "__main__":
    app.run(debug=True)
