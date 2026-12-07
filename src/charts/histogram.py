import matplotlib.pyplot as plt
from src.charts.base import BasePlot


class Histogram(BasePlot):

    def __init__(self, data, title="Histogram"):
        super().__init__(data, title)
        self._bins = 10

    def configure_bins(self, bins=10):
        self._bins = bins

    def plot(self):
        fig, ax = plt.subplots()

        ax.hist(self._data, bins=self._bins)

        ax.set_title(self._title)
        ax.set_xlabel(self._x_label)
        ax.set_ylabel(self._y_label)

        plt.tight_layout()
        return fig, ax

    def display(self):
        fig, ax = self.plot()
        plt.show()

    def save(self, filename="histogram.png"):
        fig, ax = self.plot()
        fig.savefig(filename)
        plt.close(fig)
