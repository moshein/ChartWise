import matplotlib

matplotlib.use("Agg")  # draw without opening windows

import matplotlib.pyplot as plt
import pandas as pd
import pytest


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")


@pytest.fixture
def small_df():
    return pd.DataFrame(
        {
            "group": ["a", "b", "a", "c", "b", "a", "c", "b"],
            "flag": ["yes", "no", "yes", "no", "yes", "no", "yes", "no"],
            "height": [1.0, 2.5, 1.2, 3.1, 2.4, 0.9, 3.3, 2.6],
            "weight": [10, 24, 13, 30, 23, 8, 33, 27],
            "age": [5, 7, 6, 9, 7, 4, 10, 8],
        }
    )
