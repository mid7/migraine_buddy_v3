"""
This file plots the feature importance for the forest regressor
"""
import matplotlib.pyplot as plt
from utilities import p_load


def plot_features():
    importance = p_load("data/model.p").feature_importances_
    feature_names = ['Wind', 'Temperature', 'Pressure', 'Humidity', 'Dew Point', 'UVI', 'Clouds', 'Visibility', 'Date']
    plt.pie(importance, labels=feature_names, autopct="%1.1f%%")
    plt.title("Random Forest Feature Importance")
    plt.axis("equal")
    plt.savefig("images/features.jpg", format="jpg", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    plot_features()


    