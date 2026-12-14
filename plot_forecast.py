"""
This file plots the weather/migraine forecast
1. temperature, humidity
2. wind speed, pressure
3. migraine, dp/dt
"""
import numpy as np

from utilities import p_load
from datetime import datetime as dt
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import LinearLocator


def plot_forecast():
    data = p_load("data/forecast.p")
    dpdt = abs(np.gradient([data[ts]["Pressure"] for ts in data], list(range(len(data)))))
    x = [dt.fromtimestamp(ts) for ts in data]
    fig, axs = plt.subplots(3, figsize=(6, 12))
    axt = [ax.twinx() for ax in axs]

    axs[0].plot(x, [data[ts]["Temperature"] for ts in data], color="red", label="Temperature")
    axs[0].set(ylim=(-20, 20), ylabel="Temperature, C", xlabel="Hour", title="Temperature and Humidity")
    axt[0].plot(x, [data[ts]["Humidity"] for ts in data], color="blue", label="Humidity")
    axt[0].set(ylim=(20, 100), ylabel="Humidity, %")
    axs[0].yaxis.set_major_locator(LinearLocator(9))
    axt[0].yaxis.set_major_locator(LinearLocator(9))

    axs[1].plot(x, [data[ts]["Wind"] for ts in data], color="green", label="Wind")
    axs[1].set(ylim=(0, 30), ylabel="Wind, m/s", xlabel="Hour", title="Wind and Pressure")
    axt[1].plot(x, [data[ts]["Pressure"] for ts in data], color="orange", label="Pressure")
    axt[1].set(ylim=(950, 1050), ylabel="Pressure, hPa")
    axs[1].yaxis.set_major_locator(LinearLocator(11))
    axt[1].yaxis.set_major_locator(LinearLocator(11))

    axs[2].plot(x, [data[ts]["Migraine Status"] for ts in data], color="red", label="Migraine")
    axs[2].set(ylim=(1, 5), ylabel="Migraine Status", xlabel="Hour", title="Migraine and dPdT")
    axt[2].plot(x, dpdt, color="blue", label="dPdT")
    axt[2].set(ylim=(0, 4), ylabel="dPdT, hPA")
    axs[2].yaxis.set_major_locator(LinearLocator(5))
    axt[2].yaxis.set_major_locator(LinearLocator(5))

    for n in range(3):
        axs[n].legend(loc="center", bbox_to_anchor=(0.25, -0.15))
        axs[n].grid(True)
        axs[n].vlines([n for n in x if n.hour == 0], ymin=-20, ymax=100, color="black")
        axs[n].xaxis.set_major_locator(mdates.HourLocator(interval=4))
        axs[n].xaxis.set_major_formatter(mdates.DateFormatter("%H"))
        axt[n].legend(loc="center", bbox_to_anchor=(0.75, -0.15))

    plt.tight_layout()
    fig.savefig("images/forecast.jpg", format="jpg", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    plot_forecast()


