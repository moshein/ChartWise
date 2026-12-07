import pandas as pd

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
        pass

    def identify_types(self):
        ''' Identifies the column types whether if it's continuous, binary, or categorical'''
        pass

    def get_column_info(self, column):
        ''' Gets information of the column'''
        
        pass

    def count_unique(self):
        ''' Counts number of unique values in a column'''
        
        pass

    def check_missing(self):
        ''' Checks missing values in each column'''
        
        pass

    def get_summary(self):
        ## i think redundant na sa get_column_info but not sure

        ''' Returns summary of the column'''
        pass

