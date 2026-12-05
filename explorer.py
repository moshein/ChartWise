from .core.workflow import WorkflowEngine

class Explorer:
    ''' Explores the dataset and generate the data visualization'''

    def __init__(self, data):
        pass

    def _generate_charts(self, chart_configs):
        ''' Generates charts'''
        pass

    def compare(self, x=None, y=None, kind=None):
        ''' Generates charts showing comparison of the variables'''
        pass

    def proportion(self, x=None, y= None, kind=None):
        ''' Generates charts showing proportion of the variables'''
        pass

    def relationships(self, x=None, y=None, kind=None):
        ''' Generates charts showing relationships of the variables'''
        pass

    def distribution(self, x=None, y=None, kind=None):
        ''' Generates charts showing distributions of the variables'''
        pass

    def explore(self, include=None): ## include: need kay ga-depend man sa available dataset
        ''' Generates charts showing comparison, proportion, and relationships of the variables (but only depends if the dataset meet the requirements of each graph)'''
        pass