# Author: Oshein P. Montimor

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


from .base import BasePlot

class CorrHeatmap(BasePlot):
    def __init__(self, data, title="Untitled Chart"):
        super().__init__(data, title)
        self._is_cleaned = False

    def __repr__(selfp):
        return super().__repr__()

    def __len__(self):
        return super().__len__()

    def __lt__(self, other):
        return super().__lt__(other)

    def clean_data(self):
        ''' cleans the data '''

        self._data.dropna(inplace=True)

        ## dont forget to include which rows were removed 

    def calculate_correlation(self):
        ''' calculates the correlation of the data which will also be used for creating correlation heatmap '''
        data = self._data

        ## dont forget to consider na dapat numerical values lang and not string

        return data.corr()

    def display(self):
        ''' generates the correlation heatmap and displays the graph'''

        if self._auto_clean and not self._is_cleaned:
            self.clean_data()
            self._is_cleaned = True

        ## kaso what if si user wants to clean it again but in a different way? dili na niya ma-clean again kay naka-set sya to _is_cleaned 
        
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

        plt.show




    def save(self):
        ''' saves the generated graph into a picture'''
        
        pass


    