"""
Toy datasets for trying out chartwise.

Each loader returns a ready-to-use :class:`pandas.DataFrame` with readable
column names and proper dtypes (``category`` for labels, ``bool`` for yes/no,
numbers as ``int64``/``float64``, dates as ``datetime64``).

>>> from chartwise.datasets import load_penguins, load_sales, load_student
>>> penguins = load_penguins()
"""

from .penguins import load_penguins
from .sales import load_sales
from .student import load_student

__all__ = ["load_penguins", "load_sales", "load_student"]
