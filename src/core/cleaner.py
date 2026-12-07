## for data cleaning

import pandas as pd

from ..exceptions import DataCleaningError, InvalidDataError
from ...utils import validate_dataframe


class DataCleaner:

    def __init__(self, data):
        pass

    def clean(self):
        pass

    def remove_empty_rows(self):
        pass

    def remove_empty_columns(self):
        pass

    def identify_duplicates(self):
        pass

    def check_missing_values(self):
        pass

    def get_cleaning_report(self):
        pass