## for data cleaning

from ..exceptions import DataCleaningError
from ..utils import validate_dataframe


class DataCleaner:
    """
    Cleans a DataFrame before it is analysed and plotted.

    The original data is never changed: every step works on a copy, and the
    result is available through ``cleaned_data``. Each step is recorded so
    ``get_cleaning_report()`` can tell the user what was removed.

    Parameters
    ----------
    data : pandas.DataFrame

    Examples
    --------
    >>> import pandas as pd
    >>> df = pd.DataFrame({"a": [1, 1, None], "b": [2, 2, None], "c": [None] * 3})
    >>> cleaner = DataCleaner(df)
    >>> cleaner.clean().shape
    (1, 2)
    >>> cleaner.get_cleaning_report()["rows_removed"]
    2
    """

    def __init__(self, data):
        validate_dataframe(data)
        self._original = data
        self._data = data.copy()
        self._steps = []

    # ----- properties -----
    @property
    def original_data(self):
        """pandas.DataFrame: A copy of the data as it was given."""
        return self._original.copy()

    @property
    def cleaned_data(self):
        """pandas.DataFrame: A copy of the data after the steps run so far."""
        return self._data.copy()

    @property
    def steps(self):
        """list of dict: What each cleaning step did, in order."""
        return [dict(step) for step in self._steps]

    def __len__(self):
        """Number of rows in the cleaned data."""
        return len(self._data)

    def __repr__(self):
        return (
            f"DataCleaner(rows={len(self._original)} -> {len(self._data)}, "
            f"columns={self._original.shape[1]} -> {self._data.shape[1]})"
        )

    # ----- cleaning steps -----
    def clean(self, remove_duplicates=True):
        """
        Run every cleaning step and return the cleaned DataFrame.

        Removes rows and columns that are completely empty and, by default,
        duplicate rows. Raises ``DataCleaningError`` if nothing is left.
        """
        self.remove_empty_columns()
        self.remove_empty_rows()
        if remove_duplicates:
            self.remove_duplicates()
        return self.cleaned_data

    def remove_empty_rows(self):
        """Drop rows where every value is missing."""
        return self._apply("remove_empty_rows", lambda df: df.dropna(how="all"))

    def remove_empty_columns(self):
        """Drop columns where every value is missing."""
        before = list(self._data.columns)
        result = self._apply("remove_empty_columns", lambda df: df.dropna(axis=1, how="all"))
        self._steps[-1]["columns_removed"] = [c for c in before if c not in self._data.columns]
        return result

    def remove_duplicates(self):
        """Drop rows that are exact copies of an earlier row."""
        return self._apply("remove_duplicates", lambda df: df.drop_duplicates())

    def _apply(self, step, operation):
        """Run one step on the data, record it, and stop if no data is left."""
        rows_before = len(self._data)
        result = operation(self._data)
        if result.empty:
            raise DataCleaningError(
                "No data left after cleaning.",
                step=step,
                rows_before=rows_before,
                rows_after=len(result),
                hint="Check that the dataset has values that are not missing.",
            )
        self._data = result
        self._steps.append(
            {"step": step, "rows_before": rows_before, "rows_after": len(result)}
        )
        return self.cleaned_data

    # ----- checks (they do not change the data) -----
    def identify_duplicates(self):
        """Return the rows that repeat an earlier row."""
        return self._data[self._data.duplicated()].copy()

    def check_missing_values(self):
        """Return the number of missing values per column (only columns that have some)."""
        counts = self._data.isna().sum()
        return counts[counts > 0]

    def get_cleaning_report(self):
        """Summarise what cleaning changed, as a dict."""
        removed_columns = [c for c in self._original.columns if c not in self._data.columns]
        return {
            "rows_before": len(self._original),
            "rows_after": len(self._data),
            "rows_removed": len(self._original) - len(self._data),
            "columns_before": self._original.shape[1],
            "columns_after": self._data.shape[1],
            "columns_removed": removed_columns,
            "duplicates_left": int(self._data.duplicated().sum()),
            "missing_values": {k: int(v) for k, v in self.check_missing_values().items()},
            "steps": self.steps,
        }
