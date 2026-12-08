import pandas as pd
import pytest

from chartwise import DataCleaner
from chartwise.exceptions import DataCleaningError, InvalidDataError


def make_messy():
    return pd.DataFrame(
        {
            "a": [1, 1, None, 4],
            "b": ["x", "x", None, "y"],
            "empty": [None, None, None, None],
        }
    )


def test_clean_removes_empty_rows_columns_and_duplicates():
    cleaner = DataCleaner(make_messy())
    cleaned = cleaner.clean()
    assert list(cleaned.columns) == ["a", "b"]
    assert len(cleaned) == 2
    assert len(cleaner) == 2


def test_original_data_is_not_changed():
    data = make_messy()
    DataCleaner(data).clean()
    assert data.shape == (4, 3)


def test_keep_duplicates_when_asked():
    cleaned = DataCleaner(make_messy()).clean(remove_duplicates=False)
    assert len(cleaned) == 3


def test_identify_duplicates_and_missing_values():
    cleaner = DataCleaner(make_messy())
    assert len(cleaner.identify_duplicates()) == 1
    missing = cleaner.check_missing_values()
    assert missing["empty"] == 4
    assert missing["a"] == 1


def test_cleaning_report():
    cleaner = DataCleaner(make_messy())
    cleaner.clean()
    report = cleaner.get_cleaning_report()
    assert report["rows_before"] == 4
    assert report["rows_after"] == 2
    assert report["rows_removed"] == 2
    assert report["columns_removed"] == ["empty"]
    assert [step["step"] for step in report["steps"]] == [
        "remove_empty_columns",
        "remove_empty_rows",
        "remove_duplicates",
    ]


def test_all_empty_data_raises():
    data = pd.DataFrame({"a": [None, None], "b": [None, None]})
    with pytest.raises(DataCleaningError) as info:
        DataCleaner(data).clean()
    assert info.value.step == "remove_empty_columns"


def test_rejects_non_dataframe():
    with pytest.raises(InvalidDataError):
        DataCleaner([1, 2, 3])
