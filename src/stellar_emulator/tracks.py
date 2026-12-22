import pandas as pd

HEADER_LINE = 11  # position of the column names


def load_track(path):
    """Read one MIST track file into a DataFrame."""
    with open(path) as file:
        lines = file.readlines()
    columns = lines[HEADER_LINE].lstrip("#").split()
    return pd.read_csv(path, sep=r"\s+", skiprows=12, names=columns)