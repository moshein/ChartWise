# Author: Oshein P. Montimor

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


from .base import BasePlot

class CorrHeatmap(BasePlot):
    def __init__(self, data, title="Untitled Chart"):
        super().__init__(data, title)

    def __repr__(self):
        return super().__repr__()

    def __len__(self):
        return super().__len__()

    def __lt__(self, other):
        return super().__lt__(other)


    def calculate_correlation(self):
        ''' calculates the correlation of the data which will also be used for creating correlation heatmap '''
        data = self._data

        ## dont forget to consider na dapat numerical values lang and not string

        return data.corr()

    def display(self):
        ''' generates the correlation heatmap and displays the graph'''

        cor_matrix = self.calculate_correlation()

        plt.figure(figsize=(8,7))

        plt.imshow(cor_matrix, cmap="coolwarm", vmin=-1, vmax = 1)

        plt.colorbar(label="Correlation")

        plt.xticks(
            range(len(cor_matrix.columns)),
            cor_matrix.columns,
            rotation=45
        )

        plt.yticks(
            range(len(cor_matrix.index)),
            cor_matrix.index
        )

        plt.title(self._title)

        plt.tight_layout()

        plt.show()




    def save(self):
        ''' saves the generated graph into a picture'''
        
        pass


    