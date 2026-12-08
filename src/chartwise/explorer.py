from .core.workflow import WorkflowEngine
from .utils import validate_dataframe

PURPOSES = ("comparison", "proportion", "relationship", "distribution")


class Explorer:
    ''' Explores the dataset and generate the data visualization

    The easiest way to use chartwise: give it a DataFrame and ask for a kind
    of insight. It cleans the data, works out the type of every column,
    picks charts that suit them and draws them together.

    Every method returns a ``ChartManager`` with the charts, so they can also
    be saved (``.save("charts.png")``) or looked at one by one.

    Parameters
    ----------
    data : pandas.DataFrame
    clean : bool, default True
        Remove empty rows/columns and duplicate rows first.
    max_charts : int, default 4
        Most charts per purpose when columns are picked automatically.
    show : bool, default True
        Display the charts straight away. Set to False to only build them.

    Examples
    --------
    >>> from chartwise import Explorer
    >>> from chartwise.datasets import load_penguins
    >>> explorer = Explorer(load_penguins(), show=False)
    >>> charts = explorer.compare(x="species", y="body_mass_g")
    >>> [type(chart).__name__ for chart in charts]
    ['Bar', 'Boxplot']
    '''

    def __init__(self, data, clean=True, max_charts=4, show=True):
        validate_dataframe(data)
        self._engine = WorkflowEngine(data, clean=clean, max_charts=max_charts)
        self._show = show

    def __repr__(self):
        return f"Explorer(rows={len(self.data)}, columns={self.data.shape[1]})"

    @property
    def data(self):
        ''' pandas.DataFrame: The (cleaned) data being explored.'''
        return self._engine.data.copy()

    @property
    def column_types(self):
        ''' dict: Column name -> "binary", "continuous", "categorical" or "other".'''
        return self._engine.analyzer.identify_types()

    def summary(self):
        ''' Type, dtype, unique and missing counts of every column.'''
        return self._engine.analyzer.get_summary()

    def cleaning_report(self):
        ''' What the cleaning step removed.'''
        return self._engine.cleaner.get_cleaning_report()

    def _generate_charts(self, chart_configs, show=None):
        ''' Generates charts'''
        manager = self._engine.build_charts(chart_configs)
        if (self._show if show is None else show) and len(manager):
            manager.display()
        return manager

    def _run(self, purpose, x, y, kind, show):
        return self._generate_charts(self._engine.select(purpose, x, y, kind), show)

    def compare(self, x=None, y=None, kind=None, show=None):
        ''' Generates charts showing comparison of the variables (bar charts, box plots)'''
        return self._run("comparison", x, y, kind, show)

    def proportion(self, x=None, y=None, kind=None, show=None):
        ''' Generates charts showing proportion of the variables (pie charts)'''
        return self._run("proportion", x, y, kind, show)

    def relationships(self, x=None, y=None, kind=None, show=None):
        ''' Generates charts showing relationships of the variables (scatter plots, heatmap)'''
        return self._run("relationship", x, y, kind, show)

    def distribution(self, x=None, y=None, kind=None, show=None):
        ''' Generates charts showing distributions of the variables (histograms, box plots)'''
        return self._run("distribution", x, y, kind, show)

    def plot(self, kind, x=None, y=None, show=None):
        ''' Draws one chart of the given kind, after checking it suits the columns.'''
        return self._run(None, x, y, kind, show)

    def explore(self, include=None, show=None): ## include: need kay ga-depend man sa available dataset
        ''' Generates charts showing comparison, proportion, relationships and distribution of the variables (but only those the dataset meets the requirements for)

        Parameters
        ----------
        include : list of str, optional
            Purposes to run, from "comparison", "proportion", "relationship"
            and "distribution". All of them by default.

        Returns
        -------
        dict
            Purpose -> ChartManager, only for purposes that produced charts.
        '''
        if include is None:
            include = PURPOSES
        elif isinstance(include, str):
            include = [include]

        results = {}
        for purpose in include:
            configs = self._engine.selector.select_charts(purpose)
            if configs:
                results[purpose] = self._generate_charts(configs, show)
        return results
