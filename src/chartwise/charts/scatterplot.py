# Authors: Adrian P. Sawanga & Aljean Mae T. Galarpe
import matplotlib.pyplot as plt

from ..utils import check_not_empty, check_numbers, check_same_length
from .base import BasePlot


class TrendLine:
    """Finds the best straight line (y = m*x + b) through the points."""

    def __init__(self, x, y):
        n = len(x)
        mean_x = sum(x) / n
        mean_y = sum(y) / n
        top = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
        bottom = sum((x[i] - mean_x) ** 2 for i in range(n))
        # if all x are the same, we cannot make a line
        self.slope = top / bottom if bottom != 0 else 0
        self.intercept = mean_y - self.slope * mean_x

    def predict(self, x_value):
        return self.slope * x_value + self.intercept

    def __repr__(self):
        return "y = " + str(round(self.slope, 2)) + "x + " + str(round(self.intercept, 2))


class ScatterPlot(BasePlot):  # inheritance: ScatterPlot is a BasePlot
    def __init__(self, x, y, title="Scatter Plot", xlabel="x", ylabel="y"):
        # check the data first
        check_not_empty(x, "x")
        check_not_empty(y, "y")
        check_numbers(x, "x")
        check_numbers(y, "y")
        check_same_length(x, y)
        super().__init__(list(zip(x, y)), title)
        self._x_label = xlabel
        self._y_label = ylabel
        self._x = x
        self._y = y
        # composition: a ScatterPlot HAS a TrendLine
        self._trend = TrendLine(x, y)

    # ----- getters (encapsulation) -----
    def get_x(self):
        return list(self._x)

    def get_y(self):
        return list(self._y)

    # ----- analysis methods -----
    def correlation(self):
        """How strongly x and y are related (-1 to 1)."""
        n = len(self._x)
        mean_x = sum(self._x) / n
        mean_y = sum(self._y) / n
        top = sum((self._x[i] - mean_x) * (self._y[i] - mean_y) for i in range(n))
        bx = sum((v - mean_x) ** 2 for v in self._x) ** 0.5
        by = sum((v - mean_y) ** 2 for v in self._y) ** 0.5
        if bx == 0 or by == 0:
            return 0
        return top / (bx * by)

    def describe_correlation(self):
        """Tell the correlation in words."""
        r = abs(self.correlation())
        if r >= 0.7:
            strength = "strong"
        elif r >= 0.4:
            strength = "moderate"
        else:
            return "weak or no relationship"
        direction = "positive" if self.correlation() > 0 else "negative"
        return strength + " " + direction

    def get_trendline(self):
        return self._trend

    def find_outliers(self):
        """Return points that are very far from the average of y."""
        n = len(self._y)
        mean_y = sum(self._y) / n
        std_y = (sum((v - mean_y) ** 2 for v in self._y) / n) ** 0.5
        outliers = []
        for i in range(n):
            if std_y != 0 and abs(self._y[i] - mean_y) > 2 * std_y:
                outliers.append((self._x[i], self._y[i]))
        return outliers

    # ----- drawing (overrides BaseChart.draw) -----
    def draw(self, show_trendline=True, show_outliers=True):
        plt.figure()
        plt.scatter(self._x, self._y, color="blue", label="data")

        if show_trendline:
            x_ends = [min(self._x), max(self._x)]
            y_ends = [self._trend.predict(v) for v in x_ends]
            plt.plot(x_ends, y_ends, "r--", label="trend: " + str(self._trend))

        if show_outliers:
            for (ox, oy) in self.find_outliers():
                plt.scatter(ox, oy, s=200, facecolors="none", edgecolors="orange")

        plt.title(self._title)
        plt.xlabel(self._x_label)
        plt.ylabel(self._y_label)
        plt.legend()
        plt.grid(True)

    def display(self, show_trendline=True, show_outliers=True):
        self.draw(show_trendline, show_outliers)
        plt.show()

    def save(self, filename="scatter_plot.png", show_trendline=True, show_outliers=True):
        self.draw(show_trendline, show_outliers)
        plt.savefig(filename)
        plt.close()

    # ----- dunder methods -----
    def __len__(self):
        return len(self._x)

    def __repr__(self):
        return "ScatterPlot(points=" + str(len(self)) + ", title=" + self._title + ")"

    def __eq__(self, other):
        return self._x == other._x and self._y == other._y
