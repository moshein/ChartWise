## make lang ta separate file ani para limpyo huhuh
## custom made exceptions like...
## example: 
##      class InvalidChartDataError(Exception):
##          pass

# exceptions.py

class VizliteError(Exception):
    """Base exception for *insert final name of our library*."""
    pass


class InvalidDataError(VizliteError):
    ''' Exception raised when input data is invalid'''
    pass


class InvalidChartError(VizliteError):
    ''' Exception raised when chart configuration, data, or rendering parameters are invalid'''
    pass


class InvalidColumnError(VizliteError):
    ''' Exception raised when required column is missing or has an invalid format'''
    pass


class DataCleaningError(VizliteError):
    ''' Exception raised when error occurs during data cleaning'''
    pass