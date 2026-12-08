import numpy as np
import pandas as pd

from chartwise import ScatterPlot


def test_accepts_pandas_and_numpy():
    plot = ScatterPlot(pd.Series([1, 2, 3], index=[10, 20, 30]), np.array([2, 4, 6]))
    assert plot.get_x() == [1, 2, 3]
    assert round(plot.correlation(), 6) == 1.0


def test_plot_on_given_axes():
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    plot = ScatterPlot([1, 2, 3, 4], [1, 3, 2, 4])
    returned_fig, returned_ax = plot.plot(ax=ax)
    assert returned_ax is ax and returned_fig is fig


def test_save(tmp_path):
    path = tmp_path / "scatter.png"
    ScatterPlot([1, 2, 3], [3, 2, 1]).save(str(path))
    assert path.exists()


def test_charts_compare_by_size():
    small = ScatterPlot([1, 2], [1, 2])
    big = ScatterPlot([1, 2, 3], [1, 2, 3])
    assert small < big
