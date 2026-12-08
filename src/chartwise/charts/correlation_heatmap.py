# Author: Oshein P. Montimor

import pandas as pd

from ..exceptions import InvalidChartDataError, InvalidDataError
from .base import BasePlot


class CorrHeatmap(BasePlot):
    """
    Heatmap of the correlations between the numeric columns of a DataFrame.

    Each cell is the Pearson correlation of two columns, from -1 (blue,
    opposite directions) to 1 (red, same direction). Text and other
    non-numeric columns are ignored.

    Parameters
    ----------
    data : pandas.DataFrame
        Needs at least two numeric columns.
    title : str, default "Correlation Heatmap"
    annotate : bool, default True
        Write the correlation value inside each cell.
    """

    def __init__(self, data, title="Correlation Heatmap", annotate=True):
        if not isinstance(data, pd.DataFrame):
            raise InvalidDataError(
                "CorrHeatmap needs a pandas DataFrame.",
                hint=f"Got {type(data).__name__}.",
            )
        numeric = data.select_dtypes(include="number")
        numeric = numeric.loc[:, numeric.columns[numeric.nunique(dropna=True) > 1]]
        if numeric.shape[1] < 2:
            raise InvalidChartDataError(
                "A correlation heatmap needs at least two numeric columns that vary.",
                parameter="data",
                chart="CorrHeatmap",
            )
        super().__init__(numeric, title)
        self._annotate = annotate

    def __repr__(self):
        return super().__repr__()

    def __len__(self):
        return super().__len__()

    def __lt__(self, other):
        return super().__lt__(other)

    @property
    def columns(self):
        """list: The numeric columns used in the heatmap."""
        return list(self._data.columns)

    def calculate_correlation(self):
        ''' calculates the correlation of the data which will also be used for creating correlation heatmap '''
        return self._data.corr()

    def strongest_pairs(self, n=3):
        """Return the ``n`` column pairs with the strongest correlation, strongest first."""
        matrix = self.calculate_correlation()
        pairs = []
        columns = list(matrix.columns)
        for i, first in enumerate(columns):
            for second in columns[i + 1:]:
                pairs.append((first, second, float(matrix.loc[first, second])))
        pairs.sort(key=lambda pair: abs(pair[2]), reverse=True)
        return pairs[:n]

    def plot(self, ax=None):
        ''' generates the correlation heatmap '''
        cor_matrix = self.calculate_correlation()
        size = max(5, 0.8 * len(cor_matrix.columns) + 2)
        fig, ax = self._get_axes(ax, figsize=(size, size * 0.85))

        image = ax.imshow(cor_matrix, cmap="coolwarm", vmin=-1, vmax=1)
        fig.colorbar(image, ax=ax, label="Correlation")

        ax.set_xticks(range(len(cor_matrix.columns)), cor_matrix.columns, rotation=45, ha="right")
        ax.set_yticks(range(len(cor_matrix.index)), cor_matrix.index)

        if self._annotate:
            for i in range(len(cor_matrix.index)):
                for j in range(len(cor_matrix.columns)):
                    value = cor_matrix.iloc[i, j]
                    ax.text(
                        j, i, f"{value:.2f}",
                        ha="center", va="center", fontsize=8,
                        color="white" if abs(value) > 0.6 else "black",
                    )

        self._finish(ax)
        fig.tight_layout()
        return fig, ax

    def save(self, filename="correlation_heatmap.png"):
        ''' saves the generated graph into a picture'''
        return super().save(filename)
