import requests
import json
from datetime import datetime
from google.cloud import storage
from dotenv import load_dotenv
import os

load_dotenv()

def fetch_weather(city_name, latitude, longitude):
    """
    Récupère les données météo depuis Open-Meteo API
    et les sauvegarde dans GCS Bronze
    """
    print(f"📡 Récupération météo pour {city_name}...")

    # Appel API Open-Meteo
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "wind_speed_10m",
            "precipitation"
        ],
        "timezone": "auto",
        "past_days": 7
    }

    response = requests.get(url, params=params)
    data = response.json()

    # Ajout de métadonnées
    data["city"] = city_name
    data["fetched_at"] = datetime.utcnow().isoformat()

    # Sauvegarde dans GCS Bronze
    client = storage.Client()
    bucket = client.bucket(os.getenv("GCS_BUCKET_BRONZE"))
    date_str = datetime.utcnow().strftime("%Y-%m-%d")
    blob = bucket.blob(f"weather_raw/{city_name}/{date_str}.json")
    blob.upload_from_string(json.dumps(data))

    print(f"✅ Données sauvegardées : weather_raw/{city_name}/{date_str}.json")
    return data

if __name__ == "__main__":
    fetch_weather(
        city_name="Paris",
        latitude=48.8566,
        longitude=2.3522
    )