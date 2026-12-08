import pytest

from chartwise import Histogram
from chartwise.exceptions import InvalidChartDataError, InvalidChartError


def test_plot_uses_bins():
    histogram = Histogram([1, 2, 2, 3, 3, 3], bins=3)
    fig, ax = histogram.plot()
    assert len(ax.patches) == 3
    assert histogram.bins == 3


def test_configure_bins_validates():
    histogram = Histogram([1, 2, 3])
    with pytest.raises(InvalidChartError):
        histogram.configure_bins(0)
    with pytest.raises(InvalidChartError):
        histogram.configure_bins(2.5)


def test_rejects_bad_data():
    with pytest.raises(InvalidChartDataError):
        Histogram([])
    with pytest.raises(InvalidChartDataError):
        Histogram([1, "two", 3])


def test_labels_and_save(tmp_path):
    histogram = Histogram([1, 2, 3], title="Ages").set_labels("age", "students")
    path = tmp_path / "hist.png"
    histogram.save(str(path))
    assert path.exists()
    assert histogram.x_label == "age" and histogram.y_label == "students"
