from ..utils import check_mapping
from .base import BasePlot


class Bar(BasePlot):
    """
    Bar chart of label -> value pairs, used for comparing groups.

    Parameters
    ----------
    data : dict
        Label -> number, e.g. ``{"Adelie": 152, "Gentoo": 124}``.
    title : str, default "Bar Chart"
    horizontal : bool, default False
        Draw horizontal bars (easier to read when labels are long).
    """

    def __init__(self, data, title="Bar Chart", horizontal=False):
        check_mapping(data, "data")
        super().__init__(dict(data), title)
        self._horizontal = horizontal

    def plot(self, ax=None):
        labels = [str(label) for label in self._data.keys()]
        values = list(self._data.values())

        fig, ax = self._get_axes(ax)

        if self._horizontal:
            ax.barh(labels, values)
            ax.invert_yaxis()
        else:
            ax.bar(labels, values)
            if len(labels) > 5 or max(len(label) for label in labels) > 8:
                ax.tick_params(axis="x", labelrotation=45)

        self._finish(ax)
        fig.tight_layout()
        return fig, ax

    def save(self, filename="bar_chart.png"):
        return super().save(filename)
