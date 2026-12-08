import pandas as pd

from ..utils import (
    validate_columns,
    validate_dataframe,
)


class DataAnalyzer:
    '''
    Examines a dataset by checking the characteristics of each variable (column).

    Every column gets one type:

    * ``"binary"``: exactly two different values (yes/no, male/female, 0/1).
    * ``"continuous"``: numbers with more than two different values.
    * ``"categorical"``: text or category labels.
    * ``"other"``: anything else (dates, or a column with a single value).

    Examples
    --------
    >>> import pandas as pd
    >>> df = pd.DataFrame({"sex": ["m", "f", "m"], "mass": [3.1, 4.2, 3.8], "island": ["a", "b", "c"]})
    >>> DataAnalyzer(df).identify_types()
    {'sex': 'binary', 'mass': 'continuous', 'island': 'categorical'}
    '''

    def __init__(self, data):
        validate_dataframe(data)
        self.data = data

    def __repr__(self):
        return f"DataAnalyzer(rows={len(self.data)}, columns={self.data.shape[1]})"

    def __len__(self):
        return self.data.shape[1]

    def is_binary(self, column):
        return column.nunique(dropna=True) == 2

    def is_continuous(self, column):
        return (
            pd.api.types.is_numeric_dtype(column)
            and not pd.api.types.is_bool_dtype(column)
            and column.nunique(dropna=True) > 2
        )

    def is_categorical(self, column):
        return (
            pd.api.types.is_object_dtype(column)
            or pd.api.types.is_string_dtype(column)
            or isinstance(column.dtype, pd.CategoricalDtype)
        ) and column.nunique(dropna=True) > 1

    def identify_types(self):
        ''' Identifies the column types whether if it's continuous, binary, or categorical'''
        column_types = {}

        for column_name in self.data.columns:

            column = self.data[column_name]

            if self.is_binary(column):
                column_types[column_name] = "binary"

            elif self.is_continuous(column):
                column_types[column_name] = "continuous"

            elif self.is_categorical(column):
                column_types[column_name] = "categorical"

            else:
                column_types[column_name] = "other"

        return column_types

    def column_type(self, column_name):
        ''' Returns the type of one column, e.g. "continuous" '''
        validate_columns(self.data, column_name)
        return self.identify_types()[column_name]

    def get_columns(self, *types):
        ''' Returns the names of the columns of the given type(s), e.g. get_columns("binary", "categorical") '''
        return [name for name, kind in self.identify_types().items() if kind in types]

    @property
    def numeric_columns(self):
        ''' list: Names of the continuous columns. '''
        return self.get_columns("continuous")

    @property
    def group_columns(self):
        ''' list: Names of the binary and categorical columns (usable for grouping). '''
        return self.get_columns("binary", "categorical")

    def get_column_info(self, column):
        ''' Gets information of the column (accepts a column name or a Series)'''
        if isinstance(column, str):
            validate_columns(self.data, column)
            column = self.data[column]
        stat_info = column.describe()

        return stat_info

    def count_unique(self, column):
        ''' Counts number of unique values in a column (accepts a column name or a Series)'''
        if isinstance(column, str):
            validate_columns(self.data, column)
            column = self.data[column]
        return column.nunique()

    def get_summary(self):
        ''' Returns summary of the characteristics of each column'''

        summary = {}
        column_types = self.identify_types()

        for column_name in self.data.columns:
            column = self.data[column_name]

            summary[column_name] = {
                "type": column_types[column_name],
                "dtype": str(column.dtype),
                "unique_count": int(column.nunique()),
                "missing_count": int(column.isna().sum())
            }
        return summary
