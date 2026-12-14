"""
This file plots the pressure recorded by the DPS310
"""
from utilities import p_load
import matplotlib.pyplot as plt


def plot_pressure():
    data = p_load("data/p_log.p")[:1000]
    x = []
    y = []
    for pair in data:
        if pair[1] > 10:
            continue
        x += [pair[0]]
        y += [pair[1]]

    fig, ax = plt.subplots()
    ax.plot(x, y)
    plt.ylabel("hPa")
    plt.title("Pressure Data From DPS310")
    plt.savefig("images/pressure.jpg", format="jpg", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    plot_pressure()

