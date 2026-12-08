from ..exceptions import InvalidChartError
from ..utils import check_not_empty, check_numbers
from .base import BasePlot


class Histogram(BasePlot):
    """
    Histogram of one numeric variable, used for showing its distribution.

    Parameters
    ----------
    data : list or pandas.Series of numbers
    title : str, default "Histogram"
    bins : int, default 10
    """

    def __init__(self, data, title="Histogram", bins=10):
        values = list(data)
        check_not_empty(values, "data")
        check_numbers(values, "data")
        super().__init__(values, title)
        self._bins = 10
        self.configure_bins(bins)
        self._y_label = "Count"

    @property
    def bins(self):
        """int: Number of bars the values are grouped into."""
        return self._bins

    def configure_bins(self, bins=10):
        if isinstance(bins, bool) or not isinstance(bins, int) or bins < 1:
            raise InvalidChartError(
                "bins must be a positive whole number.", chart="Histogram", hint=f"Got {bins!r}."
            )
        self._bins = bins
        return self

    def plot(self, ax=None):
        fig, ax = self._get_axes(ax)

        ax.hist(self._data, bins=self._bins, edgecolor="white")

        self._finish(ax)
        fig.tight_layout()
        return fig, ax

    def save(self, filename="histogram.png"):
        return super().save(filename)
