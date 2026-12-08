from .manager import ChartManager
from .analyzer import DataAnalyzer
from .cleaner import DataCleaner
from .selector import ChartSelector
from ..charts import Bar, Boxplot, CorrHeatmap, Histogram, Pie, ScatterPlot
from ..exceptions import InvalidChartError
from ..utils import validate_dataframe


class WorkflowEngine:
    '''Handles the 4 core workflow

    1. **Clean**: ``DataCleaner`` removes empty rows/columns and duplicates.
    2. **Analyze**: ``DataAnalyzer`` finds the type of every column.
    3. **Select**: ``ChartSelector`` picks charts that suit those types (or
       checks the chart the user asked for).
    4. **Display**: the chart objects are built and grouped in a ``ChartManager``.

    Parameters
    ----------
    data : pandas.DataFrame
    clean : bool, default True
        Run the cleaning step. Set to False to use the data exactly as given.
    max_charts : int, default 4
        Most charts suggested per purpose when columns are picked automatically.
    '''

    def __init__(self, data, clean=True, max_charts=4):
        validate_dataframe(data)
        self.cleaner = DataCleaner(data)
        self.data = self.cleaner.clean() if clean else data.copy()
        self.analyzer = DataAnalyzer(self.data)
        self.selector = ChartSelector(self.analyzer, max_charts=max_charts)

    def __repr__(self):
        return f"WorkflowEngine(rows={len(self.data)}, columns={self.data.shape[1]})"

    def select(self, purpose, x=None, y=None, kind=None):
        ''' Step 3: returns chart configurations for a purpose, or validates one ``kind``.'''
        if kind is not None:
            config = self.selector.validate_chart(kind, x, y)
            return [config]
        return self.selector.select_charts(purpose, x, y)

    def run(self, purpose, x=None, y=None, kind=None):
        ''' Runs select + build and returns a ChartManager holding the charts.'''
        return self.build_charts(self.select(purpose, x, y, kind))

    def build_charts(self, configs):
        ''' Step 4: turns chart configurations into chart objects inside a ChartManager.'''
        manager = ChartManager()
        for config in configs:
            manager.add_chart(self.build_chart(config))
        return manager

    def build_chart(self, config):
        ''' Turns one chart configuration (a dict from ChartSelector) into a chart object.'''
        kind, x, y = config["kind"], config.get("x"), config.get("y")
        data = self.data

        if kind == "bar":
            if y is None:
                values = data[x].value_counts(sort=False).sort_index()
                return Bar(values.to_dict(), title=f"Count by {x}").set_labels(x, "count")
            values = data.groupby(x, observed=True)[y].mean().dropna()
            return Bar(values.to_dict(), title=f"Average {y} by {x}").set_labels(x, f"average {y}")

        if kind == "pie":
            if y is None:
                values = data[x].value_counts().sort_index()
                return Pie(values.to_dict(), title=f"Share of {x}")
            values = data.groupby(x, observed=True)[y].sum()
            return Pie(values.to_dict(), title=f"Share of total {y} by {x}")

        if kind == "histogram":
            values = data[x].dropna()
            return Histogram(values.tolist(), title=f"Distribution of {x}").set_labels(x, "count")

        if kind == "boxplot":
            if y is None:
                return Boxplot(data[x].dropna().tolist(), title=f"Spread of {x}").set_labels(None, x)
            groups = {
                label: group[x].dropna().tolist()
                for label, group in data.groupby(y, observed=True)
                if group[x].notna().any()
            }
            return Boxplot(groups, title=f"{x} by {y}").set_labels(y, x)

        if kind == "scatter":
            pairs = data[[x, y]].dropna()
            plot = ScatterPlot(pairs[x].tolist(), pairs[y].tolist(), title=f"{y} vs {x}", xlabel=x, ylabel=y)
            return plot.set_labels(caption=f"{plot.describe_correlation()} (r = {plot.correlation():.2f})")

        if kind == "heatmap":
            columns = config.get("columns") or self.analyzer.numeric_columns
            return CorrHeatmap(data[columns])

        raise InvalidChartError(f"Unknown chart kind {kind!r}.")
