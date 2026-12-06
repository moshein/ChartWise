
import matplotlib.pyplot as plt
from base import BasePlot


class Bar(BasePlot):

    def __init__(self, data, title="Bar Chart"):
        super().__init__(data, title)

    def plot(self):
        labels = list(self._data.keys())
        values = list(self._data.values())

        fig, ax = plt.subplots()

        ax.bar(labels, values)
        ax.set_title(self._title)
        ax.set_xlabel(self._x_label)
        ax.set_ylabel(self._y_label)

        plt.tight_layout()
        return fig, ax

    def display(self):
        fig, ax = self.plot()
        plt.show()

    def save(self, filename="bar_chart.png"):
        fig, ax = self.plot()
        fig.savefig(filename)
        plt.close(fig)
