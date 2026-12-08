import math
import matplotlib.pyplot as plt

from ..charts.base import BasePlot
from ..exceptions import InvalidChartError


class ChartManager:
    ''' Groups and displays plots

    Charts are added one by one and then drawn together in a grid, in one
    figure. The manager behaves like a list of charts: ``len(manager)``,
    ``manager[0]`` and ``for chart in manager`` all work.

    Parameters
    ----------
    figsize : tuple, optional
        Size of the whole figure in inches. By default it grows with the
        number of charts.
    max_columns : int, default 2
        Most charts placed side by side in one row.
    '''

    def __init__(self, figsize=None, max_columns=2):
        self.charts = []
        self.figsize = figsize
        self.max_columns = max_columns

    def __len__(self):
        return len(self.charts)

    def __iter__(self):
        return iter(self.charts)

    def __getitem__(self, index):
        return self.charts[index]

    def __repr__(self):
        kinds = ", ".join(type(chart).__name__ for chart in self.charts)
        return f"ChartManager({len(self.charts)} charts: [{kinds}])"

    def add_chart(self, chart):
        ''' Adds a chart (any BasePlot). Returns the manager so calls can be chained.'''
        if not isinstance(chart, BasePlot):
            raise InvalidChartError(
                "Only chartwise charts can be added.",
                hint=f"Got {type(chart).__name__}; expected Bar, Pie, Histogram, Boxplot, ScatterPlot or CorrHeatmap.",
            )
        self.charts.append(chart)
        return self

    def create_layout(self):
        ''' Draws every chart into one grid figure. Returns ``(fig, axes)``.'''
        if not self.charts:
            raise InvalidChartError("There are no charts to show.", hint="Add one with add_chart().")

        n = len(self.charts)
        columns = min(self.max_columns, n)
        rows = math.ceil(n / columns)
        figsize = self.figsize or (6 * columns, 4.5 * rows)

        fig, axes = plt.subplots(rows, columns, figsize=figsize, squeeze=False)
        axes = axes.flatten()

        for chart, ax in zip(self.charts, axes):
            chart.plot(ax=ax)
        for ax in axes[n:]:
            ax.set_visible(False)  # empty cells in the last row

        fig.tight_layout()
        return fig, axes[:n]

    def display(self):
        ''' Shows all charts together.'''
        self.create_layout()
        plt.show()

    def save(self, filename="charts.png"):
        ''' Saves all charts together into one image.'''
        fig, _ = self.create_layout()
        fig.savefig(filename, bbox_inches="tight")
        plt.close(fig)
        return filename

    def clear(self):
        ''' Removes every chart.'''
        self.charts.clear()
        return self

## pang group sa plots and pang display sa plots
