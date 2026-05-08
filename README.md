# ⛅ SkyPulse Weather

A beautiful real-time weather forecast web application built with **Django** and the **OpenWeatherMap API**, featuring a dynamic glassmorphism UI.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat&logo=python)
![Django](https://img.shields.io/badge/Django-4.2-green?style=flat&logo=django)
![API](https://img.shields.io/badge/API-OpenWeatherMap-orange?style=flat)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat)

---

## 🌟 Features

- 🌡️ **Real-time weather data** for any city in the world
- 🎨 **Dynamic themes** — background changes based on weather conditions (sunny, rainy, night, snow, cloudy, etc.)
- ⏱️ **Hourly forecast** — next 8 time slots in a scrollable row
- 📅 **7-day forecast** — weekly outlook with high/low temperatures
- 📊 **Weather metrics** — humidity, wind speed, visibility, pressure, cloud cover, dew point
- 🌅 **Sunrise & Sunset** arc visualization
- 🔄 **°C / °F toggle** — click the temperature to switch units
- ✨ **Glassmorphism UI** — frosted glass cards with animated background blobs and particles
- 📱 **Fully responsive** — works on mobile and desktop

---

## 🖼️ Screenshots

| Sunny ☀️ | Rainy 🌧️ | Night 🌙 |
|-----------|-----------|----------|
| ![sunny](screenshots/sunny.png) | ![rainy](screenshots/rainy.png) | ![night](screenshots/night.png) |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Django 4.2 |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| API | OpenWeatherMap (free tier) |
| Fonts | DM Serif Display, DM Sans, Space Mono |
| Design | Glassmorphism, CSS animations |

---

## 📁 Project Structure

```
weather_project/
├── manage.py
├── requirements.txt
├── README.md
├── weather_project/
│   ├── settings.py        ← Django configuration
│   └── urls.py
└── weather/
    ├── views.py           ← API calls & data processing
    ├── urls.py
    ├── templates/
    │   └── weather/
    │       └── index.html ← Main UI template
    └── static/
        └── weather/
            ├── css/
            │   └── style.css  ← Glassmorphism styles & themes
            └── js/
                └── app.js     ← Animations & interactivity
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed ([Download here](https://www.python.org/downloads/))
- A free OpenWeatherMap API key ([Get one here](https://openweathermap.org/api))

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/your-username/skypulse-weather.git
cd skypulse-weather
```

**2. Install dependencies**
```bash
pip install Django requests
```

**3. Add your API key**

Open `weather_project/settings.py` and find the last line:
```python
OPENWEATHER_API_KEY = 'YOUR_API_KEY_HERE'
```
Replace it with your actual key:
```python
OPENWEATHER_API_KEY = 'your_actual_api_key'
```

**4. Run the server**
```bash
cd weather_project
python manage.py runserver
```

**5. Open in browser**
```
http://127.0.0.1:8000
```

---

## ⌨️ Keyboard Shortcuts

| Key | Action |
|---|---|
| `/` | Focus the search bar |
| `Esc` | Clear search input |
| Click on temperature | Toggle °C / °F |

---

## 🌐 API Used

This project uses the [OpenWeatherMap](https://openweathermap.org/) free tier API:

- `GET /data/2.5/weather` — Current weather conditions
- `GET /data/2.5/forecast` — 5-day / 3-hour forecast

The free tier allows **1,000 API calls/day** — no credit card required.

---

## 🎨 Weather Themes

| Condition | Theme |
|---|---|
| Clear sky (day) | Warm amber/orange gradient |
| Clear sky (night) | Deep purple/navy gradient |
| Few clouds | Sky blue gradient |
| Cloudy | Slate grey gradient |
| Rain / Drizzle | Deep blue gradient |
| Snow | Soft light blue gradient |
| Thunderstorm | Dark indigo gradient |
| Fog | Muted grey gradient |

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add some feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Srinivas**
- GitHub: [@SrinivasMovva2004](https://github.com/SrinivasMovva2004)

---

## 🙏 Acknowledgements

- [OpenWeatherMap](https://openweathermap.org/) for the free weather API
- [Google Weather](https://www.google.com/search?q=weather) for UI/UX inspiration
- [Django](https://www.djangoproject.com/) for the web framework
- [Google Fonts](https://fonts.google.com/) for DM Sans, DM Serif Display & Space Mono

---

> ⭐ If you found this project helpful, please consider giving it a star on GitHub!
