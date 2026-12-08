from ..exceptions import InvalidChartDataError
from ..utils import check_mapping
from .base import BasePlot


class Pie(BasePlot):
    """
    Pie chart of label -> value pairs, used for showing parts of a whole.

    Parameters
    ----------
    data : dict
        Label -> non-negative number, e.g. ``{"male": 168, "female": 165}``.
    title : str, default "Pie Chart"
    """

    def __init__(self, data, title="Pie Chart"):
        check_mapping(data, "data", allow_negative=False)
        if sum(data.values()) == 0:
            raise InvalidChartDataError(
                "A pie chart needs at least one value above zero.", parameter="data", chart="Pie"
            )
        super().__init__(dict(data), title)

    def plot(self, ax=None):
        labels = [str(label) for label in self._data.keys()]
        values = list(self._data.values())

        fig, ax = self._get_axes(ax)

        ax.pie(
            values,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90
        )
        ax.axis("equal")

        self._finish(ax)
        fig.tight_layout()
        return fig, ax

    def save(self, filename="pie_chart.png"):
        return super().save(filename)
