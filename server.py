from flask import Flask, render_template, request
from weather_dashboard import WeatherDashboard
import os

app = Flask(__name__)

# Get API key from environment variable or fallback to your key
api_key = os.getenv("WEATHER_API_KEY", "a8933eb99d58822f010819a5fbf61603")
dashboard = WeatherDashboard(api_key)

# ----------------------
# Utility function
# ----------------------
def fahrenheit_to_celsius(f):
    """Convert Fahrenheit to Celsius"""
    return round((f - 32) * 5/9, 2)

# Make the temperature conversion available in Jinja templates
app.jinja_env.filters['f_to_c'] = fahrenheit_to_celsius

# Make WeatherDashboard.format_time available in Jinja
app.jinja_env.filters['format_time'] = WeatherDashboard.format_time

# ----------------------
# Routes
# ----------------------
@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None
    forecast_data = None
    air_pollution_data = None

    if request.method == 'POST':
        city = request.form.get('city')
        if city:
            weather_data = dashboard.get_weather(city)
            forecast_data = dashboard.get_forecast(city)
            if weather_data:
                lat = weather_data['coord']['lat']
                lon = weather_data['coord']['lon']
                air_pollution_data = dashboard.get_air_pollution(lat, lon)

    return render_template(
        'index.html',
        weather_data=weather_data,
        forecast_data=forecast_data,
        air_pollution_data=air_pollution_data
    )

# ----------------------
# Run the app
# ----------------------
if __name__ == '__main__':
    app.run(debug=True)
