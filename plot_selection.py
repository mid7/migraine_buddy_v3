"""
This file plots the results of the regression model selection process
"""
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.linear_model import Ridge, SGDRegressor
from utilities import p_save, p_load
from sklearn.kernel_ridge import KernelRidge
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.svm import SVR
from sklearn.cross_decomposition import PLSRegression
from sklearn.neural_network import MLPRegressor
import matplotlib.pyplot as plt
import numpy as np

MODELS = {
    "Random Forest Regressor": RandomForestRegressor,
    "K Neighbors Regressor": KNeighborsRegressor,
    "Gradient Boosting Regressor": GradientBoostingRegressor,
    # "Ridge Regressor": Ridge,
    # "Kernel Ridge Regressor": KernelRidge,
    "Support Vector Machine": SVR,
    # "Stochastic Gradient Descent Regressor": SGDRegressor,
    # "Gaussian Process Regressor": GaussianProcessRegressor,
    "Partial Least Squares Regressor": PLSRegression,
    # "Deep Neural Network Regressor": MLPRegressor,
}


def plot_selection():
    data = p_load("data/data.p")
    target = "Migraine Status"
    x = []
    y = []
    for key, value in data.items():
        sample = [value[n] for n in value if n != target] + [key]
        x += [sample]
        y += [value[target]]

    x_train, x_test, y_train, y_test = train_test_split(x, y)
    results = {"Mean Absolute Error": [], "Root Mean Square Error": [], "R Squared": []}
    names = []
    for name, model in MODELS.items():
        m = model().fit(x_train, y_train)
        y_predict = m.predict(x_test)
        results["Mean Absolute Error"] += [mean_absolute_error(y_test, y_predict)]
        results["Root Mean Square Error"] += [np.sqrt(mean_squared_error(y_test, y_predict))]
        results["R Squared"] += [r2_score(y_test, y_predict)]
        names += [name]

    fig, ax = plt.subplots()
    ax.grouped_bar(results, tick_labels=names, group_spacing=5)
    ax.set_title('Regression Model Selection')
    ax.legend(loc='upper left', ncols=3)
    ax.tick_params("x", rotation=45, rotation_mode="xtick")
    plt.savefig("images/selection.jpg", format="jpg", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    plot_selection()

