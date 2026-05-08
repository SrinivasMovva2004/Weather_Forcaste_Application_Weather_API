import requests
from django.shortcuts import render
from django.conf import settings
from datetime import datetime, timezone
import math


def get_weather_icon(condition_id, icon_code):
    """Map OpenWeatherMap condition codes to emoji icons."""
    is_day = 'd' in icon_code
    if condition_id < 300:
        return '⛈️', 'thunderstorm'
    elif condition_id < 400:
        return '🌧️', 'drizzle'
    elif condition_id < 600:
        return '🌧️', 'rain'
    elif condition_id < 700:
        return '❄️', 'snow'
    elif condition_id < 800:
        return '🌫️', 'fog'
    elif condition_id == 800:
        return ('☀️', 'clear-day') if is_day else ('🌙', 'clear-night')
    elif condition_id == 801:
        return ('🌤️', 'partly-cloudy') if is_day else ('🌤️', 'partly-cloudy')
    elif condition_id <= 804:
        return '☁️', 'cloudy'
    return '🌡️', 'default'


def get_bg_theme(condition_id, icon_code):
    """Return CSS theme class based on weather condition."""
    is_day = 'd' in icon_code
    if not is_day:
        return 'theme-night'
    if condition_id == 800:
        return 'theme-sunny'
    elif condition_id < 800:
        return 'theme-cloudy'
    elif condition_id < 600:
        return 'theme-rain'
    elif condition_id < 700:
        return 'theme-snow'
    return 'theme-partly-cloudy'


def index(request):
    city = request.GET.get('city', 'Vijayawada')
    api_key = settings.OPENWEATHER_API_KEY
    weather_data = None
    forecast_data = None
    error = None

    try:
        # Current weather
        current_url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={api_key}&units=metric"
        )
        current_resp = requests.get(current_url, timeout=10)

        if current_resp.status_code == 401:
            error = "Invalid API key. Please set a valid OpenWeatherMap API key."
        elif current_resp.status_code == 404:
            error = f"City '{city}' not found. Please check the spelling and try again."
        elif current_resp.status_code != 200:
            error = "Weather service is temporarily unavailable. Please try again."
        else:
            current = current_resp.json()

            condition_id = current['weather'][0]['id']
            icon_code = current['weather'][0]['icon']
            emoji, condition_class = get_weather_icon(condition_id, icon_code)
            bg_theme = get_bg_theme(condition_id, icon_code)

            # Sunrise / Sunset local times
            tz_offset = current.get('timezone', 0)
            sunrise_ts = current['sys']['sunrise'] + tz_offset
            sunset_ts = current['sys']['sunset'] + tz_offset
            sunrise = datetime.fromtimestamp(sunrise_ts, tz=timezone.utc).strftime('%I:%M %p')
            sunset = datetime.fromtimestamp(sunset_ts, tz=timezone.utc).strftime('%I:%M %p')

            # Local time
            local_ts = datetime.now(timezone.utc).timestamp() + tz_offset
            local_time = datetime.fromtimestamp(local_ts, tz=timezone.utc)

            weather_data = {
                'city': current['name'],
                'country': current['sys']['country'],
                'temp': round(current['main']['temp']),
                'feels_like': round(current['main']['feels_like']),
                'temp_min': round(current['main']['temp_min']),
                'temp_max': round(current['main']['temp_max']),
                'humidity': current['main']['humidity'],
                'pressure': current['main']['pressure'],
                'visibility': round(current.get('visibility', 0) / 1000, 1),
                'wind_speed': round(current['wind']['speed'] * 3.6, 1),  # m/s to km/h
                'wind_deg': current['wind'].get('deg', 0),
                'description': current['weather'][0]['description'].title(),
                'emoji': emoji,
                'condition_class': condition_class,
                'bg_theme': bg_theme,
                'sunrise': sunrise,
                'sunset': sunset,
                'local_time': local_time.strftime('%A, %B %d · %I:%M %p'),
                'clouds': current['clouds']['all'],
                'dew_point': round(current['main']['temp'] - ((100 - current['main']['humidity']) / 5)),
            }

            # 5-day / 3-hour forecast
            forecast_url = (
                f"https://api.openweathermap.org/data/2.5/forecast"
                f"?q={city}&appid={api_key}&units=metric"
            )
            forecast_resp = requests.get(forecast_url, timeout=10)

            if forecast_resp.status_code == 200:
                forecast_json = forecast_resp.json()
                hourly = []
                daily_map = {}

                for item in forecast_json['list']:
                    dt = item['dt'] + tz_offset
                    dt_obj = datetime.fromtimestamp(dt, tz=timezone.utc)
                    cid = item['weather'][0]['id']
                    ico = item['weather'][0]['icon']
                    em, _ = get_weather_icon(cid, ico)

                    # Hourly (next 24 hours = 8 items)
                    if len(hourly) < 8:
                        hourly.append({
                            'time': dt_obj.strftime('%I %p').lstrip('0'),
                            'temp': round(item['main']['temp']),
                            'emoji': em,
                            'pop': round(item.get('pop', 0) * 100),
                        })

                    # Daily grouping
                    day_key = dt_obj.strftime('%Y-%m-%d')
                    if day_key not in daily_map:
                        daily_map[day_key] = {
                            'day': dt_obj.strftime('%A'),
                            'short_day': dt_obj.strftime('%a'),
                            'date': dt_obj.strftime('%b %d'),
                            'temps': [],
                            'emojis': [],
                            'descriptions': [],
                            'pop': [],
                        }
                    daily_map[day_key]['temps'].append(round(item['main']['temp']))
                    daily_map[day_key]['emojis'].append(em)
                    daily_map[day_key]['descriptions'].append(item['weather'][0]['description'].title())
                    daily_map[day_key]['pop'].append(round(item.get('pop', 0) * 100))

                daily = []
                for day_key, d in list(daily_map.items())[:7]:
                    daily.append({
                        'day': d['day'],
                        'short_day': d['short_day'],
                        'date': d['date'],
                        'temp_max': max(d['temps']),
                        'temp_min': min(d['temps']),
                        'emoji': d['emojis'][len(d['emojis'])//2],
                        'description': d['descriptions'][0],
                        'pop': max(d['pop']),
                    })

                forecast_data = {
                    'hourly': hourly,
                    'daily': daily,
                }

    except requests.exceptions.ConnectionError:
        error = "Unable to connect to weather service. Check your internet connection."
    except requests.exceptions.Timeout:
        error = "Weather service timed out. Please try again."
    except Exception as e:
        error = f"An unexpected error occurred: {str(e)}"

    context = {
        'weather': weather_data,
        'forecast': forecast_data,
        'error': error,
        'city_query': city,
        'api_key_placeholder': False,
        'quick_cities': ['Mumbai', 'Delhi', 'London', 'New York', 'Tokyo', 'Paris', 'Sydney', 'Dubai'],
    }
    return render(request, 'weather/index.html', context)
