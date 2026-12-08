import pandas as pd
import pytest

from chartwise import DataAnalyzer
from chartwise.exceptions import InvalidColumnError, InvalidDataError


def test_identify_types(small_df):
    types = DataAnalyzer(small_df).identify_types()
    assert types == {
        "group": "categorical",
        "flag": "binary",
        "height": "continuous",
        "weight": "continuous",
        "age": "continuous",
    }


def test_single_value_column_is_other():
    data = pd.DataFrame({"same": [1, 1, 1], "x": [1, 2, 3]})
    assert DataAnalyzer(data).column_type("same") == "other"


def test_bool_column_is_binary():
    data = pd.DataFrame({"ok": [True, False, True]})
    assert DataAnalyzer(data).column_type("ok") == "binary"


def test_column_groups(small_df):
    analyzer = DataAnalyzer(small_df)
    assert analyzer.numeric_columns == ["height", "weight", "age"]
    assert analyzer.group_columns == ["group", "flag"]
    assert analyzer.get_columns("binary") == ["flag"]


def test_summary(small_df):
    summary = DataAnalyzer(small_df).get_summary()
    group = summary["group"]
    assert group["type"] == "categorical"
    assert group["dtype"] in ("object", "str")  # pandas 3 calls text "str"
    assert group["unique_count"] == 3
    assert group["missing_count"] == 0


def test_column_info_and_count_unique_accept_names(small_df):
    analyzer = DataAnalyzer(small_df)
    assert analyzer.count_unique("group") == 3
    assert analyzer.get_column_info("height")["max"] == 3.3


def test_unknown_column_suggests_name(small_df):
    with pytest.raises(InvalidColumnError) as info:
        DataAnalyzer(small_df).column_type("hieght")
    assert info.value.suggestions == {"hieght": "height"}


def test_rejects_empty_data():
    with pytest.raises(InvalidDataError):
        DataAnalyzer(pd.DataFrame())
