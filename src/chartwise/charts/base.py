## parent (application of inheritance)

from abc import ABC, abstractmethod

import matplotlib.pyplot as plt


class BasePlot(ABC):
    """
    Parent class of every chartwise chart.

    A chart keeps its data, a title, axis labels and a caption. Each child
    class draws itself in ``plot(ax)``; ``display()`` and ``save()`` are
    shared, so a chart can be shown on its own or drawn into one cell of a
    bigger figure (see ``ChartManager``).
    """

    def __init__(self, data, title="Untitled Chart"):
        self._title = title
        self._data = data
        self._x_label = ""
        self._y_label = ""
        self._caption = ""

    # ----- properties (encapsulation) -----
    @property
    def title(self):
        """str: The chart title."""
        return self._title

    @title.setter
    def title(self, value):
        self._title = str(value)

    @property
    def x_label(self):
        """str: Label of the x-axis."""
        return self._x_label

    @property
    def y_label(self):
        """str: Label of the y-axis."""
        return self._y_label

    @property
    def caption(self):
        """str: Short note shown under the chart."""
        return self._caption

    def set_labels(self, x_label=None, y_label=None, caption=None):
        """Set the axis labels and caption. Returns the chart so calls can be chained."""
        if x_label is not None:
            self._x_label = str(x_label)
        if y_label is not None:
            self._y_label = str(y_label)
        if caption is not None:
            self._caption = str(caption)
        return self

    # ----- dunder methods -----
    def __repr__(self):
        return (
            f"{self.__class__.__name__} \ntitle= {self._title!r}, \nn= {len(self._data)}, \nx_label = {self._x_label}, \ny_label = {self._y_label}, \ncaption = {self._caption}"
        )

    def __len__(self):
        return len(self._data)

    def __lt__(self, other):
        """Charts are ordered by how many data points they show."""
        if not isinstance(other, BasePlot):
            return NotImplemented
        return len(self) < len(other)

    # ----- drawing -----
    @abstractmethod
    def plot(self, ax=None):
        """
        Draw the chart on ``ax`` (a new figure is made when ``ax`` is None).

        Returns ``(fig, ax)``.
        """

    def _get_axes(self, ax=None, figsize=None):
        """Return ``(fig, ax)``: the given axes, or a new figure with one axes."""
        if ax is None:
            fig, ax = plt.subplots(figsize=figsize)
        else:
            fig = ax.figure
        return fig, ax

    def _finish(self, ax):
        """Write the title, axis labels and caption on ``ax``."""
        ax.set_title(self._title)
        if self._x_label:
            ax.set_xlabel(self._x_label)
        if self._y_label:
            ax.set_ylabel(self._y_label)
        if self._caption:
            ax.annotate(
                self._caption,
                xy=(0.5, 0),
                xycoords="axes fraction",
                xytext=(0, -32),
                textcoords="offset points",
                ha="center",
                va="top",
                fontsize=8,
                color="dimgray",
            )

    def display(self):
        """Displays the chart"""
        self.plot()
        plt.show()

    def save(self, filename="chart.png"):
        """Saves the chart to an image"""
        fig, _ = self.plot()
        fig.savefig(filename, bbox_inches="tight")
        plt.close(fig)
        return filename
