"""chartwise - an object-oriented data visualization library."""

__version__ = "0.1.0"

from .charts import Bar, BasePlot, Boxplot, CorrHeatmap, Histogram, Pie, ScatterPlot, TrendLine
from .core import ChartManager, ChartSelector, DataAnalyzer, DataCleaner, WorkflowEngine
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
    "Boxplot",
    "ChartManager",
    "ChartSelector",
    "ChartwiseError",
    "CorrHeatmap",
    "DataAnalyzer",
    "DataCleaner",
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
    "WorkflowEngine",
    "__version__",
]
