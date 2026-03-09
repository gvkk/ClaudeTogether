# ClaudeTogether Weather CLI

A simple command-line tool to check current weather for any city using the [Open-Meteo](https://open-meteo.com/) API. No API key required.

## Usage

```bash
python weather.py <city> [options]
```

### Examples

```bash
python weather.py London
python weather.py "New York" -f
python weather.py Tokyo --mph --inches
python weather.py Paris -f --mph --inches
```

### Options

| Flag | Description |
|------|-------------|
| `-f`, `--fahrenheit` | Show temperature in Fahrenheit (default: Celsius) |
| `--mph` | Show wind speed in mph (default: km/h) |
| `--inches` | Show precipitation in inches (default: mm) |

## Sample Output

```
Weather for London, England, United Kingdom
  Condition:    Overcast
  Temperature:  53.0°F (feels like 49.7°F)
  Humidity:     82%
  Precipitation:0.0 inch
  Wind:         6.3 mph SW
```

## Requirements

- Python 3.9+
- No external dependencies
