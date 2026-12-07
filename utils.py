## utils == utilities
## For example:
## - Checking whether input data is empty.
## - Validating whether the input contains numerical values.
## - Checking whether two datasets have equal lengths.
## - Validating chart titles or configuration values.

## MAIN PURPOSE: handle all errors in the library (not just raise errors)
## use try-except function hekhek (not sure askdjfh)

from .src.exceptions import InvalidColumnError
import pandas as pd


def validate_dataframe(data):
    """
    Checks whether the input is a valid pandas DataFrame.
    """
    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if data.empty:
        raise ValueError("The provided dataset is empty.")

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
        raise InvalidColumnError(
            f"Column(s) not found: {missing_columns}"
        )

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
