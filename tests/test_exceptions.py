import pytest

import chartwise
from chartwise.exceptions import (
    ChartwiseError,
    DataCleaningError,
    InvalidChartDataError,
    InvalidChartError,
    InvalidColumnError,
    InvalidDataError,
    VizliteError,
)

ALL_ERRORS = [
    InvalidDataError,
    InvalidChartError,
    InvalidChartDataError,
    InvalidColumnError,
    DataCleaningError,
]


@pytest.mark.parametrize("error_class", ALL_ERRORS)
def test_every_error_is_a_chartwise_error(error_class):
    assert issubclass(error_class, ChartwiseError)
    with pytest.raises(ChartwiseError, match="something broke"):
        raise error_class("something broke")


@pytest.mark.parametrize("error_class", [ChartwiseError, *ALL_ERRORS])
def test_every_error_has_a_docstring(error_class):
    assert error_class.__doc__ and error_class.__doc__.strip()


def test_invalid_data_error_is_also_value_error():
    assert issubclass(InvalidDataError, ValueError)
    with pytest.raises(ValueError):
        raise InvalidDataError("bad data")


def test_invalid_chart_data_error_has_both_parents():
    assert issubclass(InvalidChartDataError, InvalidChartError)
    assert issubclass(InvalidChartDataError, InvalidDataError)


def test_vizlite_error_is_old_name_for_chartwise_error():
    assert VizliteError is ChartwiseError


def test_errors_are_exported_from_package():
    assert chartwise.ChartwiseError is ChartwiseError
    assert chartwise.InvalidChartDataError is InvalidChartDataError


def test_scatterplot_raises_chartwise_error():
    with pytest.raises(ChartwiseError):
        chartwise.ScatterPlot([1, 2], [1])


# ----- stored details, properties and dunder methods -----

def test_base_error_message_hint_and_repr():
    error = ChartwiseError("No data.", hint="Load a dataset first.")
    assert error.message == "No data."
    assert error.hint == "Load a dataset first."
    assert str(error) == "No data. Hint: Load a dataset first."
    assert repr(error) == "ChartwiseError('No data.')"
    assert str(ChartwiseError("Plain message.")) == "Plain message."


def test_properties_are_read_only():
    error = ChartwiseError("x")
    with pytest.raises(AttributeError):
        error.message = "changed"


def test_invalid_chart_error_shows_chart_name():
    error = InvalidChartError("bins must be positive.", chart="Histogram")
    assert error.chart == "Histogram"
    assert str(error) == "[Histogram] bins must be positive."


def test_invalid_chart_data_error_stores_parameter():
    error = InvalidChartDataError("'x' must not be empty.", parameter="x", chart="ScatterPlot")
    assert error.parameter == "x"
    assert error.chart == "ScatterPlot"
    assert str(error) == "[ScatterPlot] 'x' must not be empty."


def test_invalid_column_error_suggests_close_names():
    error = InvalidColumnError("agee", available_columns=["age", "sex", "absences"])
    assert error.missing_columns == ["agee"]
    assert error.suggestions == {"agee": "age"}
    assert str(error) == "Column(s) not found: ['agee']. Hint: Did you mean 'age'?"
    assert len(error) == 1
    assert "agee" in error and "age" not in error


def test_invalid_column_error_several_columns_and_reason():
    error = InvalidColumnError(["agee", "zzz"], ["age", "sex"])
    assert error.suggestions == {"agee": "age"}
    assert "zzz" in error and len(error) == 2

    typed = InvalidColumnError("sex", ["age", "sex"], reason="must be numeric")
    assert typed.reason == "must be numeric"
    assert typed.suggestions == {}
    assert str(typed) == "Column(s) must be numeric: ['sex']."


def test_invalid_column_error_returns_copies():
    error = InvalidColumnError(["agee"], ["age"])
    error.missing_columns.append("hacked")
    error.suggestions["x"] = "y"
    assert error.missing_columns == ["agee"]
    assert error.suggestions == {"agee": "age"}


def test_data_cleaning_error_details():
    error = DataCleaningError(
        "No rows left after cleaning.",
        step="remove_empty_rows", rows_before=120, rows_after=0,
    )
    assert error.step == "remove_empty_rows"
    assert error.rows_removed == 120
    assert str(error) == "No rows left after cleaning. (step: 'remove_empty_rows', rows: 120 -> 0)"
    assert DataCleaningError("oops").rows_removed is None


def test_validate_columns_raises_with_suggestion():
    import pandas as pd
    from chartwise.utils import validate_columns

    data = pd.DataFrame({"age": [15, 16], "sex": ["F", "M"]})
    with pytest.raises(InvalidColumnError) as caught:
        validate_columns(data, ["agee", "sex"])
    assert caught.value.missing_columns == ["agee"]
    assert caught.value.suggestions == {"agee": "age"}


def test_scatterplot_error_names_the_bad_parameter():
    with pytest.raises(InvalidChartDataError) as caught:
        chartwise.ScatterPlot([1, "a"], [1, 2])
    assert caught.value.parameter == "x"
    assert "'a'" in caught.value.hint


@pytest.mark.parametrize("error", [
    InvalidColumnError("agee", ["age"]),
    InvalidChartDataError("bad", parameter="x", chart="Bar", hint="fix it"),
    DataCleaningError("oops", step="clean", rows_before=3, rows_after=1),
])
def test_errors_survive_pickling(error):
    import pickle

    copy = pickle.loads(pickle.dumps(error))
    assert type(copy) is type(error)
    assert str(copy) == str(error)
