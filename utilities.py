"""
This file contains common functions.
"""
import pickle


def p_load(filename):
    print(f"Loading {filename}...")
    return pickle.load(open(filename, "rb"))


def p_save(filename, data):
    print(f"Saving {filename}...")
    with open(filename, 'wb') as file:
        pickle.dump(data, file)


if __name__ == "__main__":
    print(p_load("data/data.p"))

