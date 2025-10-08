import requests
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Grab variables from .env
API_KEY = os.getenv("WEATHER_API_KEY")
DEFAULT_CITY = os.getenv("DEFAULT_CITY")
UNIT = os.getenv("UNIT")

print("DEBUG all env:", os.environ)


def main():
    # For now, just show what’s loaded
    print("API_KEY:", API_KEY)
    print("Default city:", DEFAULT_CITY)
    print("Unit:", UNIT)

    url = "https://api.openweathermap.org/data/2.5/weather"

    city = input("Enter a city:")

    params = {
        "q": city,
        "appid":API_KEY,
        "units": UNIT
    }

    response=requests.get(url, params=params)
    print("status code:",response.status_code)
    print("Raw JSON:",response.json())

    if response.status_code == 200:
        data = response.json()

    else:
        print("Error:", response.json()["message"])

    data=response.json()
    if not data:
        return None
    return {
        "city": data.get("name"),
        "temperature": data["main"]["temp"],
        "condition": data["weather"][0]["description"]}
   #print(f"Weather in {city}:")
   # print(f"Temperature: {round(data['main']['temp'],1)}°C")
   # print(f"Humidity: {data['main']['humidity']}%")
   # print(f"Condition: {data['weather'][0]['description'].title()}")
   # print(f"Wind Speed: {data['wind']['speed']} m/s")


if __name__ == "__main__":
    main()
