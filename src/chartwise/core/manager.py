import math
import matplotlib.pyplot as plt

from ..charts.base import BasePlot
from ..exceptions import InvalidChartError

from ..charts.bar import Bar
from ..charts.pie import Pie
from ..charts.histogram import Histogram
from ..charts.boxplot import Boxplot
from ..charts.scatterplot import ScatterPlot
from ..charts.correlation_heatmap import CorrHeatmap


class ChartManager:
    ''' Groups and displays plots

    Charts are added one by one and then drawn together in a grid, in one
    figure. The manager behaves like a list of charts: ``len(manager)``,
    ``manager[0]`` and ``for chart in manager`` all work.

        Parameters
    ----------
    data : pandas.DataFrame
        The dataset used to prepare chart data.
    figsize : tuple, optional
        Size of the whole figure in inches.
        By default it grows with the number of charts.
    max_columns : int, default 2
        Maximum number of charts placed side by side.'''

    def __init__(self, data, figsize=None, max_columns=2):
        self.data = data
        self.charts = []
        self.figsize = figsize

        if max_columns < 1:
            raise ValueError("max_columns must be at least 1.")

        self.max_columns = max_columns

    def __len__(self):
        return len(self.charts)

    def __iter__(self):
        return iter(self.charts)

    def __getitem__(self, index):
        return self.charts[index]

    def __repr__(self):
        kinds = ", ".join(
            type(chart).__name__ for chart in self.charts
        )

        return f"ChartManager({len(self.charts)} charts: [{kinds}])"

    def prepare_data(self, configuration):
        chart = configuration["chart"]

        if chart == "bar":
            x = configuration["x"]

            if "y" in configuration:
                y = configuration["y"]
                aggregation = configuration["aggregation"]

                if aggregation == "mean":
                    prepared_data = (
                        self.data.groupby(x)[y]
                        .mean()
                        .to_dict()
                    )
                else:
                    raise InvalidChartError(
                        f"Unsupported bar aggregation: {aggregation}"
                    )

            else: 
                prepared_data = (
                    self.data[x]
                    .value_counts()
                    .to_dict()
                )

        elif chart == "histogram":
            x = configuration["x"]
            prepared_data = self.data[x].tolist()

        elif chart == "boxplot":
            y = configuration["y"]

            if "x" in configuration:
                x = configuration["x"]

                prepared_data = {
                    group: values.tolist()
                    for group, values in self.data.groupby(x)[y]
                }
            else:
                prepared_data = self.data[y].tolist()

        elif chart == "scatterplot":
            x = configuration["x"]
            y = configuration["y"]

            prepared_data = {
                "x": self.data[x].tolist(),
                "y": self.data[y].tolist()
            }

        elif chart == "heatmap":
            columns = configuration["columns"]
            prepared_data = self.data[columns]

        elif chart == "pie":
            x = configuration["x"]

            prepared_data = (
                self.data[x]
                .value_counts()
                .to_dict()
            )

        else:
            raise InvalidChartError(f"Unsupported chart type: {chart}")

        return prepared_data
    
    def create_chart(self, configuration):
        chart_type = configuration["chart"]

        prepared_data = self.prepare_data(configuration)

        if chart_type == "bar":
            chart = Bar(prepared_data)

        elif chart_type == "pie":
            chart = Pie(prepared_data)

        elif chart_type == "histogram":
            chart = Histogram(prepared_data)

        elif chart_type == "boxplot":
            chart = Boxplot(prepared_data)

        elif chart_type == "scatterplot":
            chart = ScatterPlot(
                x = prepared_data["x"],
                y = prepared_data["y"]
            )

        elif chart_type == "heatmap":
            chart = CorrHeatmap(prepared_data)

        return chart

    def add_chart_from_config(self, configuration):
        chart = self.create_chart(configuration)
        self.add_chart(chart)

        return self

    def add_chart(self, chart):
        if not isinstance(chart, BasePlot):
            raise InvalidChartError("Only ChartWise chart objects can be added")

        self.charts.append(chart)

        return self

    def create_layout(self):
        if not self.charts:
            raise InvalidChartError(
                "There are no charts to show."
            )

        n = len(self.charts)

        columns = min(self.max_columns, n)
        rows = math.ceil(n / columns)

        figsize = self.figsize or (6 * columns, 4.5 * rows)

        fig, axes = plt.subplots(
            rows,
            columns,
            figsize=figsize,
            squeeze=False
        )

        axes = axes.flatten()

        for chart, ax in zip(self.charts, axes):
            chart.plot(ax=ax)

        for ax in axes[n:]:
            ax.set_visible(False)

        fig.tight_layout()

        return fig, axes[:n]

    def display(self):
        self.create_layout()
        plt.show()

    def save(self, filename="charts.png"):
        fig, _ = self.create_layout()

        fig.savefig(filename, bbox_inches="tight")

        plt.close(fig)

        return filename

    def clear(self):
        self.charts.clear()
        return self

## pang group sa plots and pang display sa plots
