import matplotlib
matplotlib.use("Agg")  # no popup window while testing

import pytest
from data_visualization_library import ScatterPlot
from data_visualization_library.exceptions import InvalidChartDataError


def test_correlation_positive():
    sp = ScatterPlot([1, 2, 3, 4], [2, 4, 6, 8])
    assert round(sp.correlation(), 2) == 1.0
    assert sp.describe_correlation() == "strong positive"


def test_correlation_negative():
    sp = ScatterPlot([1, 2, 3], [3, 2, 1])
    assert sp.describe_correlation() == "strong negative"


def test_trendline():
    sp = ScatterPlot([1, 2, 3], [3, 5, 7])
    assert sp.get_trendline().slope == 2
    assert sp.get_trendline().intercept == 1


def test_outliers():
    y = [5] * 20 + [100]
    sp = ScatterPlot(list(range(21)), y)
    assert sp.find_outliers() == [(20, 100)]


def test_empty_data():
    with pytest.raises(InvalidChartDataError):
        ScatterPlot([], [])


def test_different_length():
    with pytest.raises(InvalidChartDataError):
        ScatterPlot([1, 2], [1])


def test_not_numbers():
    with pytest.raises(InvalidChartDataError):
        ScatterPlot([1, "a"], [1, 2])


def test_dunder_methods():
    a = ScatterPlot([1, 2], [1, 2])
    b = ScatterPlot([1, 2], [1, 2])
    assert a == b
    assert len(a) == 2
    assert "ScatterPlot" in repr(a)


def test_save(tmp_path):
    sp = ScatterPlot([1, 2, 3], [1, 2, 3])
    sp.save(str(tmp_path / "plot.png"))
    assert (tmp_path / "plot.png").exists()
