## utils == utilities
## For example:
## - Checking whether input data is empty.
## - Validating whether the input contains numerical values.
## - Checking whether two datasets have equal lengths.
## - Validating chart titles or configuration values.

## MAIN PURPOSE: handle all errors in the library (not just raise errors)
## use try-except function hekhek (not sure askdjfh)

from numbers import Real

import pandas as pd

from .exceptions import InvalidChartDataError, InvalidColumnError, InvalidDataError


def validate_dataframe(data):
    """
    Checks whether the input is a valid pandas DataFrame.
    """
    if not isinstance(data, pd.DataFrame):
        raise InvalidDataError(
            "Input must be a pandas DataFrame.",
            hint=f"Got {type(data).__name__}. Try pandas.DataFrame(your_data).",
        )

    if data.empty:
        raise InvalidDataError("The provided dataset is empty.")

    return True

def validate_columns(data, columns):
    '''
    Checks whether the input has valid columns
    '''
    if isinstance(columns, str):
        columns = [columns]

    missing_columns = []

    for column in columns:
        if column not in data.columns:
            missing_columns.append(column)

    if missing_columns:
        raise InvalidColumnError(missing_columns, available_columns=data.columns)

    return True

def is_empty(data):
    """
    Check whether a dataset or input is empty.
    """
    if data is None:
        return True

    if isinstance(data, pd.DataFrame):
        return data.empty

    if isinstance(data, (list, tuple, dict, str)):
        return len(data) == 0

    return False


def is_numeric(series):
    """
    Check whether a pandas Series contains numerical data.
    """
    return pd.api.types.is_numeric_dtype(series)


def is_categorical(series):
    """
    Check whether a pandas Series contains categorical data.
    """
    return (
        pd.api.types.is_object_dtype(series)
        or isinstance(series.dtype, pd.CategoricalDtype)
        or pd.api.types.is_bool_dtype(series)
    )


def get_unique_count(series):
    """
    Return the number of unique non-missing values.
    """
    return series.nunique(dropna=True)


def get_missing_count(series):
    """
    Return the number of missing values.
    """
    return series.isna().sum()


def get_complete_cases(data, columns):
    """
    Return rows with no missing values in selected columns.
    """
    validate_columns(data, columns)

    if isinstance(columns, str):
        columns = [columns]

    return data.dropna(subset=columns).copy()


def check_not_empty(values, name="data"):
    """
    Raise InvalidChartDataError if a sequence of chart values is empty.
    """
    if values is None or len(values) == 0:
        raise InvalidChartDataError(f"'{name}' must not be empty.", parameter=name)


def check_numbers(values, name="data"):
    """
    Raise InvalidChartDataError if any value is not a real number.
    """
    for value in values:
        if isinstance(value, bool) or not isinstance(value, Real):
            raise InvalidChartDataError(
                f"'{name}' must contain only numbers.",
                parameter=name,
                hint=f"Found {value!r} of type {type(value).__name__}.",
            )


def check_same_length(x, y):
    """
    Raise InvalidChartDataError if x and y differ in length.
    """
    if len(x) != len(y):
        raise InvalidChartDataError(
            "'x' and 'y' must have the same length.",
            parameter="y",
            hint=f"x has {len(x)} values but y has {len(y)}.",
        )


def check_mapping(data, name="data", allow_negative=True):
    """
    Raise InvalidChartDataError unless ``data`` is a non-empty mapping of
    label -> number (used by bar and pie charts).
    """
    if not hasattr(data, "items"):
        raise InvalidChartDataError(
            f"'{name}' must be a dict of label -> number.",
            parameter=name,
            hint="For example {'cats': 3, 'dogs': 5}, or series.value_counts().to_dict().",
        )
    check_not_empty(data, name)
    values = list(data.values())
    check_numbers(values, name)
    if not allow_negative and any(value < 0 for value in values):
        raise InvalidChartDataError(f"'{name}' must not contain negative values.", parameter=name)
