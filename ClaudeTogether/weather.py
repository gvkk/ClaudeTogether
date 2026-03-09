import sys
import urllib.request
import urllib.parse
import json


def geocode(city: str) -> tuple[float, float, str]:
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={urllib.parse.quote(city)}&count=1"
    with urllib.request.urlopen(url) as r:
        data = json.loads(r.read())
    if not data.get("results"):
        print(f"City not found: {city}")
        sys.exit(1)
    result = data["results"][0]
    label = f"{result['name']}, {result.get('admin1', '')}, {result['country']}"
    return result["latitude"], result["longitude"], label


def get_weather(lat: float, lon: float, temp_unit: str = "celsius", wind_unit: str = "kmh", precip_unit: str = "mm") -> dict:
    params = (
        f"latitude={lat}&longitude={lon}"
        "&current=temperature_2m,relative_humidity_2m,apparent_temperature,"
        "precipitation,weather_code,wind_speed_10m,wind_direction_10m"
        f"&temperature_unit={temp_unit}&wind_speed_unit={wind_unit}&precipitation_unit={precip_unit}"
    )
    url = f"https://api.open-meteo.com/v1/forecast?{params}"
    with urllib.request.urlopen(url) as r:
        return json.loads(r.read())


WMO_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Icy fog",
    51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
    61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
    71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow", 77: "Snow grains",
    80: "Slight showers", 81: "Moderate showers", 82: "Violent showers",
    85: "Slight snow showers", 86: "Heavy snow showers",
    95: "Thunderstorm", 96: "Thunderstorm w/ hail", 99: "Thunderstorm w/ heavy hail",
}

WIND_DIRS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]


def wind_direction(degrees: float) -> str:
    return WIND_DIRS[round(degrees / 45) % 8]


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Check current weather for a city.")
    parser.add_argument("city", nargs="*", help="City name")
    parser.add_argument("-f", "--fahrenheit", action="store_true", help="Show temperature in Fahrenheit")
    parser.add_argument("--mph", action="store_true", help="Show wind speed in mph")
    parser.add_argument("--inches", action="store_true", help="Show precipitation in inches")
    args = parser.parse_args()

    city = " ".join(args.city) if args.city else input("Enter city name: ").strip()
    if not city:
        parser.print_help()
        sys.exit(1)

    lat, lon, label = geocode(city)
    temp_unit = "fahrenheit" if args.fahrenheit else "celsius"
    wind_unit = "mph" if args.mph else "kmh"
    precip_unit = "inch" if args.inches else "mm"
    data = get_weather(lat, lon, temp_unit, wind_unit, precip_unit)
    c = data["current"]
    units = data["current_units"]

    code = c["weather_code"]
    condition = WMO_CODES.get(code, f"Unknown (code {code})")
    wind_dir = wind_direction(c["wind_direction_10m"])

    print(f"\nWeather for {label}")
    print(f"  Condition:    {condition}")
    print(f"  Temperature:  {c['temperature_2m']}{units['temperature_2m']} (feels like {c['apparent_temperature']}{units['apparent_temperature']})")
    print(f"  Humidity:     {c['relative_humidity_2m']}{units['relative_humidity_2m']}")
    print(f"  Precipitation:{c['precipitation']} {units['precipitation']}")
    print(f"  Wind:         {c['wind_speed_10m']} {units['wind_speed_10m']} {wind_dir}")
    print()


if __name__ == "__main__":
    main()
