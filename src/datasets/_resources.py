"""Helpers for reading the CSV files bundled inside ``chartwise/datasets/data``."""

from importlib import resources

import pandas as pd


def read_bundled_csv(filename, **read_csv_kwargs):
    """
    Read one of the CSV files shipped with chartwise into a DataFrame.

    Parameters
    ----------
    filename : str
        Name of the file inside the ``chartwise/datasets/data`` folder,
        for example ``"penguins.csv"``.
    **read_csv_kwargs
        Extra keyword arguments passed on to :func:`pandas.read_csv`.

    Returns
    -------
    pandas.DataFrame
        The raw contents of the CSV file.
    """
    data_file = resources.files("chartwise.datasets") / "data" / filename
    with data_file.open("r", encoding="utf-8") as handle:
        return pd.read_csv(handle, **read_csv_kwargs)
