"""Palmer Penguins toy dataset."""

import pandas as pd

from ._resources import read_bundled_csv

_CATEGORY_ORDER = {
    "species": ["Adelie", "Chinstrap", "Gentoo"],
    "island": ["Biscoe", "Dream", "Torgersen"],
    "sex": ["female", "male"],
}

_MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]


def load_penguins(dropna=False):
    """
    Load the Palmer Penguins dataset.

    Size measurements for 344 penguins of three species, collected on three
    islands in the Palmer Archipelago, Antarctica, from 2007 to 2009.
    It works well for histograms (body mass), scatter plots (bill length vs.
    bill depth), bar and pie charts (species, island) and correlation heatmaps.

    Parameters
    ----------
    dropna : bool, default False
        If True, drop the 11 rows that have a missing value, leaving 333 rows.
        The default keeps them so the data can also be used to demonstrate
        data cleaning.

    Returns
    -------
    pandas.DataFrame
        One row per penguin with these columns:

        ================== ========== =========================================
        Column             dtype      Description
        ================== ========== =========================================
        species            category   Adelie, Chinstrap or Gentoo
        island             category   Biscoe, Dream or Torgersen
        bill_length_mm     float64    Bill (culmen) length in millimetres
        bill_depth_mm      float64    Bill (culmen) depth in millimetres
        flipper_length_mm  float64    Flipper length in millimetres
        body_mass_g        float64    Body mass in grams
        sex                category   female or male (missing for 11 birds)
        year               int64      Year of observation (2007-2009)
        ================== ========== =========================================

        Missing values are stored as ``NaN``. Measurements are floats (not
        integers) so that missing values work with matplotlib.

    Notes
    -----
    Source: Horst, A. M., Hill, A. P., & Gorman, K. B. (2020).
    *palmerpenguins: Palmer Archipelago (Antarctica) penguin data*,
    https://allisonhorst.github.io/palmerpenguins/. Data collected by
    Dr. Kristen Gorman and the Palmer Station LTER. License: CC0 1.0.

    Examples
    --------
    >>> from chartwise.datasets import load_penguins
    >>> penguins = load_penguins()
    >>> penguins.shape
    (344, 8)
    """
    data = read_bundled_csv("penguins.csv", na_values=["NA"])

    for column in _MEASUREMENT_COLUMNS:
        data[column] = data[column].astype("float64")
    data["year"] = data["year"].astype("int64")
    for column, categories in _CATEGORY_ORDER.items():
        data[column] = pd.Categorical(data[column], categories=categories)

    if dropna:
        data = data.dropna().reset_index(drop=True)

    return data
