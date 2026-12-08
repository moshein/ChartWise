from ..exceptions import InvalidChartDataError
from ..utils import check_not_empty, check_numbers
from .base import BasePlot


class Boxplot(BasePlot):
    """
    Box plot, used for showing the spread of numbers and comparing groups.

    The box covers the middle half of the values, the line inside it is the
    median, and the dots beyond the whiskers are outliers.

    Parameters
    ----------
    data : list of numbers, or dict of group -> list of numbers
        One list draws one box; a dict draws one box per group, e.g.
        ``{"Adelie": [3750, 3800], "Gentoo": [5000, 5200]}``.
    title : str, default "Box Plot"
    """

    def __init__(self, data, title="Box Plot"):
        if hasattr(data, "items"):
            groups = {str(label): list(values) for label, values in data.items()}
        else:
            groups = {"": list(data)}

        check_not_empty(groups, "data")
        for label, values in groups.items():
            name = f"data[{label!r}]" if label else "data"
            check_not_empty(values, name)
            check_numbers(values, name)

        super().__init__(groups, title)

    @property
    def groups(self):
        """list of str: The group names, one per box."""
        return list(self._data)

    def __len__(self):
        """Total number of values across all boxes."""
        return sum(len(values) for values in self._data.values())

    def summary(self):
        """Return ``{group: {"min", "q1", "median", "q3", "max"}}`` for every box."""
        result = {}
        for label, values in self._data.items():
            ordered = sorted(values)
            result[label] = {
                "min": ordered[0],
                "q1": _quantile(ordered, 0.25),
                "median": _quantile(ordered, 0.5),
                "q3": _quantile(ordered, 0.75),
                "max": ordered[-1],
            }
        return result

    def plot(self, ax=None):
        fig, ax = self._get_axes(ax)

        labels = list(self._data)
        ax.boxplot(list(self._data.values()))
        ax.set_xticks(range(1, len(labels) + 1), labels)
        if len(labels) > 5 or max(len(label) for label in labels) > 8:
            ax.tick_params(axis="x", labelrotation=45)

        self._finish(ax)
        fig.tight_layout()
        return fig, ax

    def save(self, filename="box_plot.png"):
        return super().save(filename)


def _quantile(ordered, q):
    """Linear-interpolated quantile of an already sorted list (same rule as numpy's default)."""
    if not ordered:
        raise InvalidChartDataError("Cannot compute a quantile of no values.")
    position = (len(ordered) - 1) * q
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    return ordered[lower] + (ordered[upper] - ordered[lower]) * (position - lower)
