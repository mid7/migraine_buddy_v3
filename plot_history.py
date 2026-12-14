"""
This file plots the user data over time.
"""
from datetime import datetime as dt
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
from utilities import p_load


def plot_history():
    """Begin by reformatting the data to years/months/days"""
    data = p_load("data/data.p")
    migraine_severity = {}
    for key, value in data.items():
        severity = value["Migraine Status"]
        datetime_object = dt.fromtimestamp(key)
        year = datetime_object.year
        migraine_severity.setdefault(year, {})
        month = datetime_object.month
        migraine_severity[year].setdefault(month, {})
        day = datetime_object.day
        migraine_severity[year][month].setdefault(day, 0)
        max_severity = migraine_severity[year][month][day]
        migraine_severity[year][month][day] = max(severity, max_severity)

    """Next reformat data to show daily maximum migraine severity"""
    categories = {3: {}, 4: {}, 5: {}}
    for year, year_dict in migraine_severity.items():
        if year < 2024:
            continue
        for month, month_dict in year_dict.items():
            for day_max in month_dict.values():
                while day_max > 2:
                    categories[day_max].setdefault(year, np.zeros(12))
                    categories[day_max][year][month-1] += 1
                    day_max -= 1

    """Next reformat the data so that the monthly average daily maximum is timestamped"""
    x = []
    y = []
    for year, year_dict in migraine_severity.items():
        if year < 2024:
            continue
        for month, month_dict in year_dict.items():
            x += [dt(year, month, 1)]
            y += [np.mean(list(month_dict.values()))]

    """Plot the data"""
    fig, axs = plt.subplots(4, figsize=(6, 12))
    for category, data in categories.items():
        bottom = np.zeros(12)
        for year, totals in data.items():
            axs[category-3].bar(list(range(1, 13)), totals, 0.5, label=year, bottom=bottom)
            axs[category-3].set_ylim(0, 60)
            bottom += totals

    axs[0].legend(loc="upper left", bbox_to_anchor=(1, 1))
    axs[0].set_title("N Moderate Migraines by Month")
    axs[1].set_title("N Severe Migraines by Month")
    axs[2].set_title("N Extreme Migraines by Month")
    axs[3].set_title("Monthly Average Migraine Severity")
    axs[3].plot(x, y)
    axs[3].xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    axs[3].xaxis.set_major_locator(mdates.MonthLocator(interval=12))
    fig.subplots_adjust(hspace=1)
    plt.tight_layout()
    fig.savefig("images/history.jpg", format="jpg", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    plot_history()

