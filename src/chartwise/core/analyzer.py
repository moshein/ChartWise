import pandas as pd

##from analyzer import DataAnalyzer

from ..utils import (
    validate_dataframe,
    is_numeric,
    is_categorical,
    get_unique_count,
    get_missing_count
)

class DataAnalyzer:
    '''
    examines dataset by checking characteristics sa each variables (or columns)

    '''

    def __init__(self, data):
        self.data = data

    ## suggestion: (self, data: DataAnalyzer())

    def is_binary(self, column):
        if column.nunique() == 2:
            return True
        else:
            return False

    def is_continuous(self, column):
        if pd.api.types.is_numeric_dtype(column):
            if not self.is_binary(column):
                return True
        else:
            return False

    def is_categorical(self, column):
        return (
            pd.api.types.is_object_dtype(column)
            or pd.api.types.is_string_dtype(column)
            or isinstance(column.dtype, pd.CategoricalDtype)
        )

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
    
    def get_column_info(self, column):
        ''' Gets information of the column'''
        stat_info = column.describe()

        return stat_info

    def count_unique(self, column):
        ''' Counts number of unique values in a column'''
        return column.nunique()
        
    
    def get_summary(self):
        ''' Returns summary of the chraacteristics of each column'''

        summary = {}
        column_types = self.identify_types()

        for column_name in self.data.columns:
            column = self.data[column_name]

            summary[column_name] = {
                "type": column_types[column_name],
                "dtype": str(column.dtype),
                "unique_count": column.nunique(),
                "missing_count": column.isna().sum()
            }
        return summary
