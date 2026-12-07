"""
Custom exceptions raised by chartwise.

Every error that chartwise raises on purpose is a subclass of
:class:`ChartwiseError`, so a user can catch all of them at once::

    from chartwise.exceptions import ChartwiseError

    try:
        plot = ScatterPlot([], [])
    except ChartwiseError as error:
        print(f"chartwise could not make the chart: {error}")

Each exception also stores extra details about what went wrong, available
through read-only properties (for example ``error.missing_columns`` or
``error.parameter``), and can carry a ``hint`` telling the user how to fix it.

The hierarchy is::

    Exception
    └── ChartwiseError
        ├── InvalidDataError        (also a ValueError)
        │   └── InvalidChartDataError
        ├── InvalidChartError
        │   └── InvalidChartDataError
        ├── InvalidColumnError
        └── DataCleaningError
"""

from difflib import get_close_matches


class ChartwiseError(Exception):
    """
    Base class for every exception raised by chartwise.

    Catch this class to handle any chartwise error without listing each
    subclass. The library raises one of the more specific subclasses.

    Parameters
    ----------
    message : str, optional
        Human-readable explanation of what went wrong.
    hint : str, optional
        Suggestion for fixing the problem. It is added to the end of the
        error text as ``"Hint: ..."``.

    Examples
    --------
    >>> error = ChartwiseError("The chart has no data.", hint="Load a dataset first.")
    >>> str(error)
    'The chart has no data. Hint: Load a dataset first.'
    >>> error.hint
    'Load a dataset first.'
    """

    def __init__(self, message="", *, hint=None):
        super().__init__(message)
        self._message = str(message)
        self._hint = hint

    @property
    def message(self):
        """str: The explanation of what went wrong, without the hint."""
        return self._message

    @property
    def hint(self):
        """str or None: Suggestion for fixing the problem, if there is one."""
        return self._hint

    def __str__(self):
        """Return the message, followed by the hint when one is given."""
        if self._hint:
            return f"{self._message} Hint: {self._hint}".strip()
        return self._message

    def __repr__(self):
        """Return a developer-friendly representation, e.g. ``InvalidDataError('...')``."""
        return f"{type(self).__name__}({self._message!r})"


# Old name from when the library was called "vizlite". Kept so code that
# still imports VizliteError keeps working; new code should use ChartwiseError.
VizliteError = ChartwiseError


class InvalidDataError(ChartwiseError, ValueError):
    """
    Raised when the input data cannot be used.

    Typical causes are passing something that is not a pandas DataFrame,
    passing an empty dataset, or asking for a dataset or option that does
    not exist. It is also a :class:`ValueError`, so ``except ValueError``
    catches it too.

    Parameters
    ----------
    message : str, optional
        Explanation of what is wrong with the data.
    hint : str, optional
        Suggestion for fixing the problem.

    Examples
    --------
    >>> from chartwise.datasets import load_student
    >>> load_student("science")
    Traceback (most recent call last):
        ...
    chartwise.exceptions.InvalidDataError: subject must be one of ['math', 'portuguese'], got 'science'.
    """


class InvalidChartError(ChartwiseError):
    """
    Raised when a chart cannot be created as requested.

    Typical causes are an unknown chart kind, a chart that does not suit
    the selected columns (for example, a pie chart of a continuous column),
    or invalid configuration such as a non-positive number of bins.

    Parameters
    ----------
    message : str, optional
        Explanation of what is wrong with the chart.
    chart : str, optional
        Name of the chart involved, such as ``"Histogram"``. When given, it
        is shown at the start of the error text.
    hint : str, optional
        Suggestion for fixing the problem.

    Examples
    --------
    >>> str(InvalidChartError("bins must be a positive number.", chart="Histogram"))
    '[Histogram] bins must be a positive number.'
    """

    def __init__(self, message="", *, chart=None, hint=None):
        super().__init__(message, hint=hint)
        self._chart = chart

    @property
    def chart(self):
        """str or None: Name of the chart that caused the error."""
        return self._chart

    def __str__(self):
        """Return the error text, prefixed with the chart name when known."""
        text = super().__str__()
        if self._chart:
            return f"[{self._chart}] {text}"
        return text


class InvalidChartDataError(InvalidChartError, InvalidDataError):
    """
    Raised when the values given to a chart are unusable.

    Typical causes are empty data, non-numeric values where numbers are
    required, or ``x`` and ``y`` sequences of different lengths. Because it
    inherits from both :class:`InvalidChartError` and
    :class:`InvalidDataError`, either of those can be used to catch it.

    Parameters
    ----------
    message : str, optional
        Explanation of what is wrong with the values.
    parameter : str, optional
        Name of the argument that holds the bad values, such as ``"x"``.
    chart : str, optional
        Name of the chart involved, such as ``"ScatterPlot"``.
    hint : str, optional
        Suggestion for fixing the problem.

    Examples
    --------
    >>> from chartwise import ScatterPlot
    >>> from chartwise.exceptions import InvalidChartDataError
    >>> try:
    ...     ScatterPlot([1, 2], [1])
    ... except InvalidChartDataError as error:
    ...     print(error)
    ...     print(error.parameter)
    'x' and 'y' must have the same length. Hint: x has 2 values but y has 1.
    y
    """

    def __init__(self, message="", *, parameter=None, chart=None, hint=None):
        super().__init__(message, chart=chart, hint=hint)
        self._parameter = parameter

    @property
    def parameter(self):
        """str or None: Name of the argument that holds the bad values."""
        return self._parameter


class InvalidColumnError(ChartwiseError):
    """
    Raised when requested columns are missing or have the wrong type.

    The error remembers which columns caused the problem. When the columns
    that do exist are given, it also looks for close spellings and suggests
    them, so a typo such as ``"agee"`` produces ``Did you mean 'age'?``.

    Parameters
    ----------
    columns : str or list of str
        The column name(s) that caused the error.
    available_columns : iterable of str, optional
        The columns the DataFrame actually has. Used to suggest corrections.
    reason : str, default "not found"
        What is wrong with the columns, for example ``"must be numeric"``.
    hint : str, optional
        Suggestion for fixing the problem. If omitted, a "Did you mean ...?"
        hint is built from the suggestions, when there are any.

    Examples
    --------
    >>> error = InvalidColumnError("agee", available_columns=["age", "sex"])
    >>> str(error)
    "Column(s) not found: ['agee']. Hint: Did you mean 'age'?"
    >>> error.missing_columns
    ['agee']
    >>> error.suggestions
    {'agee': 'age'}
    >>> len(error)
    1
    >>> "agee" in error
    True
    """

    def __init__(self, columns=(), available_columns=None, *, reason="not found", hint=None):
        if isinstance(columns, str):
            columns = [columns]
        self._columns = list(columns)
        self._available_columns = list(available_columns) if available_columns is not None else []
        self._reason = reason
        self._suggestions = self._find_suggestions()

        if hint is None and self._suggestions:
            hint = "Did you mean " + ", ".join(
                f"{repr(match)} (for {repr(column)})" if len(self._suggestions) > 1 else repr(match)
                for column, match in self._suggestions.items()
            ) + "?"

        super().__init__(f"Column(s) {reason}: {self._columns}.", hint=hint)

    def _find_suggestions(self):
        """Map each bad column to the closest existing column name, if any."""
        names = {str(column): column for column in self._available_columns}
        suggestions = {}
        for column in self._columns:
            matches = get_close_matches(str(column), list(names), n=1, cutoff=0.6)
            if matches and names[matches[0]] != column:
                suggestions[column] = names[matches[0]]
        return suggestions

    @property
    def missing_columns(self):
        """list: The column name(s) that caused the error (a copy)."""
        return list(self._columns)

    @property
    def available_columns(self):
        """list: The columns that do exist, if they were given (a copy)."""
        return list(self._available_columns)

    @property
    def reason(self):
        """str: What is wrong with the columns, e.g. ``"not found"``."""
        return self._reason

    @property
    def suggestions(self):
        """dict: Bad column name -> closest existing column name (a copy)."""
        return dict(self._suggestions)

    def __len__(self):
        """Return how many columns caused the error."""
        return len(self._columns)

    def __contains__(self, column):
        """Return True if ``column`` is one of the columns that caused the error."""
        return column in self._columns


class DataCleaningError(ChartwiseError):
    """
    Raised when the data cleaning step fails.

    For example, when removing empty rows or columns would leave no data
    to plot. The error can record which cleaning step failed and how many
    rows there were before and after it.

    Parameters
    ----------
    message : str, optional
        Explanation of what went wrong.
    step : str, optional
        Name of the cleaning step that failed, such as
        ``"remove_empty_rows"``.
    rows_before, rows_after : int, optional
        Number of rows before and after the step.
    hint : str, optional
        Suggestion for fixing the problem.

    Examples
    --------
    >>> error = DataCleaningError(
    ...     "No rows left after cleaning.",
    ...     step="remove_empty_rows", rows_before=120, rows_after=0,
    ... )
    >>> str(error)
    "No rows left after cleaning. (step: 'remove_empty_rows', rows: 120 -> 0)"
    >>> error.rows_removed
    120
    """

    def __init__(self, message="", *, step=None, rows_before=None, rows_after=None, hint=None):
        super().__init__(message, hint=hint)
        self._step = step
        self._rows_before = rows_before
        self._rows_after = rows_after

    @property
    def step(self):
        """str or None: Name of the cleaning step that failed."""
        return self._step

    @property
    def rows_before(self):
        """int or None: Number of rows before the step."""
        return self._rows_before

    @property
    def rows_after(self):
        """int or None: Number of rows after the step."""
        return self._rows_after

    @property
    def rows_removed(self):
        """int or None: ``rows_before - rows_after``, when both are known."""
        if self._rows_before is None or self._rows_after is None:
            return None
        return self._rows_before - self._rows_after

    def __str__(self):
        """Return the error text followed by the step and row counts, when known."""
        details = []
        if self._step:
            details.append(f"step: {self._step!r}")
        if self._rows_before is not None and self._rows_after is not None:
            details.append(f"rows: {self._rows_before} -> {self._rows_after}")
        text = super().__str__()
        if details:
            return f"{text} ({', '.join(details)})"
        return text
