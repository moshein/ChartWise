
import matplotlib.pyplot as plt
from base import BasePlot


class Pie(BasePlot):

    def __init__(self, data, title="Pie Chart"):
        super().__init__(data, title)

    def plot(self):
        labels = list(self._data.keys())
        values = list(self._data.values())

        fig, ax = plt.subplots()

        ax.pie(
            values,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title(self._title)
        ax.axis("equal")

        plt.tight_layout()
        return fig, ax

    def display(self):
        fig, ax = self.plot()
        plt.show()

    def save(self, filename="pie_chart.png"):
        fig, ax = self.plot()
        fig.savefig(filename)
        plt.close(fig)
