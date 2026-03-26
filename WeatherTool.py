import requests

def weather_tool(lat: str, lon: str) -> dict:

    with requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,rain,wind_speed_10m") as result:

        result = result.json()

    return result