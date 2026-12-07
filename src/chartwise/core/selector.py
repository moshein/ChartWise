from ..utils import validate_columns
from ..exceptions import (
    InvalidChartError,
    InvalidColumnError
)

class ChartSelector:
    ''' 
    For automated selection: It identifies suitable charts
    For manual selection: It verifies user's requested chart
    '''

    def __init__(self, analyzer):
        self.analyzer = analyzer

    def select_comparison_charts(self, x=None, y=None):
        ''' Identifies suitable comparison charts'''
        pass

    def select_proportion_charts(self, x=None, y=None):
        ''' Identifies suitable proportion charts'''
        pass

    def select_relationship_charts(self, x=None, y=None):
        ''' Identifies suitable relationship chcarts'''
        pass

    def validate_chart(self, kind, x=None, y=None):
        ''' Validate the user's requested chart'''
        pass