"""
This file plots a PCA transformation of the data
"""
import matplotlib.pyplot as plt
from utilities import p_load
from sklearn.decomposition import PCA
from matplotlib.patches import Patch


def plot_pca():
    c_map = {1: "lime", 2: "cyan", 3: "blue", 4: "magenta", 5: "red"}
    statuses = ["None", "Aura", "Impaired", "Incapacitated", "Incoherent"]
    data = p_load("data/data.p")
    target = "Migraine Status"
    x = []
    y = []
    for value in data.values():
        sample = [value[n] for n in value if n != target]
        x += [sample]
        y += [value[target]]
    pca = PCA(n_components=2)
    x = pca.fit_transform(x)
    y = [c_map[n] for n in y]
    handles = [Patch(facecolor=color, label=status) for color, status in zip(c_map.values(), statuses)]
    fig, ax = plt.subplots()
    ax.scatter(x[:, 0], x[:, 1], color=y, s=1)
    ax.set_title('Weather Data PCA Representation')
    ax.legend(handles=handles, title="Migraine Status")
    plt.savefig("images/pca.jpg", format="jpg", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    plot_pca()

