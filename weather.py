import sys
import requests


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_coordinates(city: str) -> tuple[float, float, str, str]:
    params = {"name": city, "count": 1, "language": "ro", "format": "json"}
    resp = requests.get(GEOCODING_URL, params=params)
    resp.raise_for_status()
    data = resp.json()

    if "results" not in data or not data["results"]:
        print(f"Eroare: orașul '{city}' nu a fost găsit.", file=sys.stderr)
        sys.exit(1)

    result = data["results"][0]
    lat = result["latitude"]
    lon = result["longitude"]
    name = result["name"]
    country = result.get("country", "")
    return lat, lon, name, country


def get_weather(lat: float, lon: float) -> dict:
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
        "timezone": "auto",
    }
    resp = requests.get(WEATHER_URL, params=params)
    resp.raise_for_status()
    return resp.json()


def main():
    if len(sys.argv) > 1:
        city = " ".join(sys.argv[1:])
    else:
        city = input("Introduceți orașul: ").strip()

    if not city:
        print("Eroare: nu ați specificat niciun oraș.", file=sys.stderr)
        sys.exit(1)

    lat, lon, name, country = get_coordinates(city)
    weather = get_weather(lat, lon)

    current = weather["current_weather"]
    temp = current["temperature"]
    wind_speed = current["windspeed"]
    wmo_code = current["weathercode"]

    print(f"Vremea în {name}, {country}")
    print(f"Temperatură: {temp}°C")
    print(f"Vânt: {wind_speed} km/h")
    print(f"Cod vreme (WMO): {wmo_code}")


if __name__ == "__main__":
    main()
