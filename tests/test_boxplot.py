import pytest

from chartwise import Boxplot
from chartwise.exceptions import InvalidChartDataError


def test_single_box():
    box = Boxplot([1, 2, 3, 4, 5])
    assert box.summary()[""] == {"min": 1, "q1": 2, "median": 3, "q3": 4, "max": 5}
    assert len(box) == 5


def test_grouped_boxes():
    box = Boxplot({"a": [1, 2, 3], "b": [10, 20, 30, 40]})
    assert box.groups == ["a", "b"]
    assert len(box) == 7
    assert box.summary()["b"]["median"] == 25
    fig, ax = box.plot()
    assert [label.get_text() for label in ax.get_xticklabels()] == ["a", "b"]


def test_rejects_empty_group():
    with pytest.raises(InvalidChartDataError):
        Boxplot({"a": [1, 2], "b": []})


def test_rejects_text_values():
    with pytest.raises(InvalidChartDataError):
        Boxplot(["x", "y"])
