import pandas as pd
import pytest

from chartwise import CorrHeatmap
from chartwise.exceptions import InvalidChartDataError, InvalidDataError


def make_data():
    return pd.DataFrame(
        {
            "x": [1, 2, 3, 4, 5],
            "double_x": [2, 4, 6, 8, 10],
            "minus_x": [5, 4, 3, 2, 1],
            "label": list("abcde"),
        }
    )


def test_ignores_text_columns():
    heatmap = CorrHeatmap(make_data())
    assert heatmap.columns == ["x", "double_x", "minus_x"]


def test_correlation_values():
    matrix = CorrHeatmap(make_data()).calculate_correlation()
    assert matrix.loc["x", "double_x"] == pytest.approx(1.0)
    assert matrix.loc["x", "minus_x"] == pytest.approx(-1.0)


def test_strongest_pairs():
    pairs = CorrHeatmap(make_data()).strongest_pairs(1)
    assert abs(pairs[0][2]) == pytest.approx(1.0)


def test_save(tmp_path):
    path = tmp_path / "heatmap.png"
    CorrHeatmap(make_data()).save(str(path))
    assert path.exists()


def test_needs_two_numeric_columns():
    with pytest.raises(InvalidChartDataError):
        CorrHeatmap(pd.DataFrame({"x": [1, 2, 3], "label": ["a", "b", "c"]}))


def test_needs_dataframe():
    with pytest.raises(InvalidDataError):
        CorrHeatmap([[1, 2], [3, 4]])
