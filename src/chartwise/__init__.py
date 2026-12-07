"""chartwise - an object-oriented data visualization library."""

__version__ = "0.1.0"

from .charts import Bar, BasePlot, CorrHeatmap, Histogram, Pie, ScatterPlot, TrendLine
from .exceptions import (
    ChartwiseError,
    DataCleaningError,
    InvalidChartDataError,
    InvalidChartError,
    InvalidColumnError,
    InvalidDataError,
    VizliteError,
)
from .explorer import Explorer

__all__ = [
    "Bar",
    "BasePlot",
    "ChartwiseError",
    "CorrHeatmap",
    "DataCleaningError",
    "Explorer",
    "Histogram",
    "InvalidChartDataError",
    "InvalidChartError",
    "InvalidColumnError",
    "InvalidDataError",
    "Pie",
    "ScatterPlot",
    "TrendLine",
    "VizliteError",
    "__version__",
]
