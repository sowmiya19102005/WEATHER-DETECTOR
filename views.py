import requests
from django.shortcuts import render

def weather_view(request):
    api_key = "  # Replace with your OpenWeatherMap API key"
    city = request.GET.get("city", "New York")  # Default city

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    weather_data = response.json()

    if weather_data.get("cod") != 200:
        weather_data = None  # Handle invalid city names

    return render(request, "weather/weather.html", {"weather": weather_data, "city": city})

