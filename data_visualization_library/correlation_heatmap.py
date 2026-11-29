# Author: Oshein P. Montimor

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


from .base import BasePlot

class Heatmap(BasePlot):
    def __init__(self, data, title="Untitled Chart"):
        super().__init__(data, title)

    def __repr__(self):
        return super().__repr__()

    def __len__(self):
        return super().__len__()

    def __lt__(self, other):
        return super().__lt__(other)


    