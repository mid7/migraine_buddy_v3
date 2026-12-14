"""
This file creates a new sample with the current weather and current migraine intensity,
trains a random forest model on the data,
and uses the forest model with the weather forecast to predict migraine intensity
"""
import requests
from datetime import datetime as dt
from utilities import p_save, p_load
from sklearn.ensemble import RandomForestRegressor
from dotenv import load_dotenv
import os


""""https://openweathermap.org/api/one-call-3"""
load_dotenv()
API_KEY = os.getenv("API_KEY")
LAT = 64.08
LON = -21.56
ONE_CALL = f"https://api.openweathermap.org/data/3.0/onecall?lat={LAT}&lon={LON}&appid={API_KEY}"


def collect(status):
    """This function collects the current weather data and saves it along with the current migraine status"""
    status = int(status)
    data = p_load("data/data.p")
    print("Requesting weather data...")
    one_call = requests.get(ONE_CALL).json()
    data[int(dt.now().timestamp())] = {
        "Migraine Status": status,
        "Wind": one_call["current"]["wind_speed"],
        "Temperature": one_call["current"]["temp"] - 273.15,
        "Pressure": one_call["current"]["pressure"],
        "Humidity": one_call["current"]["humidity"],
        "Dew Point": one_call["current"]["dew_point"] - 273.15,
        "UVI": one_call["current"]["uvi"],
        "Clouds": one_call["current"]["clouds"],
        "Visibility": one_call["current"].setdefault("visibility", 10000) // 100,
    }
    p_save("data/data.p", data)


def update():
    """This function trains a random forest regressor on the data"""
    data = p_load("data/data.p")
    target = "Migraine Status"
    x = []
    y = []
    for key, value in data.items():
        sample = [value[n] for n in value if n != target] + [key]
        x += [sample]
        y += [value[target]]

    model = RandomForestRegressor().fit(x, y)
    p_save("data/model.p", model)


def forecast():
    """This function collects the weather forecast and uses the model to predict migraines"""
    one_call = requests.get(ONE_CALL).json()
    data = {}
    for entry in one_call["hourly"]:
        ts = entry["dt"]
        data[ts] = {}
        data[ts]["Wind"] = entry["wind_speed"]
        data[ts]["Temperature"] = entry["temp"] - 273.15
        data[ts]["Pressure"] = entry["pressure"]
        data[ts]["Humidity"] = entry["humidity"]
        data[ts]["Dew Point"] = entry["dew_point"] - 273.15
        data[ts]["UVI"] = entry["uvi"]
        data[ts]["Clouds"] = entry["clouds"]
        data[ts]["Visibility"] = entry.setdefault("visibility", 10000) // 100

    x = []
    for key, value in data.items():
        sample = [value[n] for n in value] + [key]
        x += [sample]

    model = p_load("data/model.p")
    y = model.predict(x)
    for ts, prediction in zip(data.keys(), y):
        data[ts]["Migraine Status"] = prediction

    p_save("data/forecast.p", data)
    return data


if __name__ == "__main__":
    print(forecast())


