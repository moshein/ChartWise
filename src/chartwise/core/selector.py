from ..utils import validate_columns
from ..exceptions import (
    InvalidChartError,
    InvalidColumnError
)

# Kinds of chart the selector knows, and what each one is for.
CHART_KINDS = {
    "bar": "comparison",
    "boxplot": "comparison",
    "pie": "proportion",
    "scatter": "relationship",
    "heatmap": "relationship",
    "histogram": "distribution",
}

MAX_BAR_GROUPS = 15   # more bars than this become unreadable
MAX_PIE_SLICES = 8    # more slices than this become unreadable


class ChartSelector:
    '''
    For automated selection: It identifies suitable charts
    For manual selection: It verifies user's requested chart

    Every method returns a list of chart configurations, plain dicts such as
    ``{"kind": "bar", "x": "species", "y": "body_mass_g", "purpose": "comparison"}``.
    ``WorkflowEngine`` turns them into chart objects.

    Parameters
    ----------
    analyzer : DataAnalyzer
        Tells the selector what type each column is.
    max_charts : int, default 4
        Most charts suggested per purpose when columns are picked automatically.
    '''

    def __init__(self, analyzer, max_charts=4):
        self.analyzer = analyzer
        self.max_charts = max_charts

    def __repr__(self):
        return f"ChartSelector(columns={len(self._types())}, max_charts={self.max_charts})"

    # ----- helpers -----
    @property
    def data(self):
        return self.analyzer.data

    def _types(self):
        return self.analyzer.identify_types()

    def _n_groups(self, column):
        return self.data[column].nunique(dropna=True)

    def _group_columns(self, limit):
        ''' Binary and categorical columns that have between 2 and ``limit`` groups. '''
        return [c for c in self.analyzer.group_columns if 2 <= self._n_groups(c) <= limit]

    def _is_numeric(self, column):
        return self._types()[column] == "continuous"

    def _is_group(self, column, limit):
        return self._types()[column] in ("binary", "categorical") and 2 <= self._n_groups(column) <= limit

    def _check(self, *columns):
        names = [c for c in columns if c is not None]
        if names:
            validate_columns(self.data, names)

    @staticmethod
    def _config(kind, x=None, y=None, **extra):
        config = {"kind": kind, "x": x, "y": y, "purpose": CHART_KINDS[kind]}
        config.update(extra)
        return config

    # ----- automated selection -----
    def select_comparison_charts(self, x=None, y=None):
        ''' Identifies suitable comparison charts (bar charts and box plots across groups)'''
        self._check(x, y)
        if x is not None and y is not None and self._is_numeric(x) and not self._is_numeric(y):
            x, y = y, x  # the group column goes on the x-axis

        if x is not None:
            charts = [self.validate_chart("bar", x, y)]
            if y is not None and self._is_numeric(y):
                charts.append(self.validate_chart("boxplot", y, x))
            return charts

        groups = self._group_columns(MAX_BAR_GROUPS)
        numbers = self.analyzer.numeric_columns
        if y is not None:
            if not self._is_numeric(y):
                raise InvalidChartError(
                    f"Cannot compare groups by {y!r}: it is not a numeric column.",
                    hint=f"Numeric columns: {numbers}",
                )
            numbers = [y]
        charts = []
        for group in groups:
            if numbers:
                charts.append(self._config("bar", group, numbers[0], agg="mean"))
                charts.append(self._config("boxplot", numbers[0], group))
            else:
                charts.append(self._config("bar", group, None, agg="count"))
        return charts[: self.max_charts]

    def select_proportion_charts(self, x=None, y=None):
        ''' Identifies suitable proportion charts (pie charts)'''
        self._check(x, y)
        if x is not None:
            return [self.validate_chart("pie", x, y)]
        charts = [self._config("pie", column, y) for column in self._group_columns(MAX_PIE_SLICES)]
        return charts[: self.max_charts]

    def select_relationship_charts(self, x=None, y=None):
        ''' Identifies suitable relationship charts (scatter plots and a correlation heatmap)'''
        self._check(x, y)
        if x is not None and y is not None:
            return [self.validate_chart("scatter", x, y)]

        numbers = self.analyzer.numeric_columns
        if x is not None:
            if not self._is_numeric(x):
                raise InvalidChartError(
                    f"Cannot show relationships of {x!r}: it is not a numeric column.",
                    hint=f"Numeric columns: {numbers}",
                )
            others = [c for c in numbers if c != x]
            pairs = sorted(
                ((x, other) for other in others),
                key=lambda pair: abs(self._corr(*pair)),
                reverse=True,
            )
            return [self._config("scatter", a, b) for a, b in pairs[: self.max_charts]]

        charts = []
        if len(numbers) >= 3:
            charts.append(self._config("heatmap", columns=numbers))
        pairs = [(a, b) for i, a in enumerate(numbers) for b in numbers[i + 1:]]
        pairs.sort(key=lambda pair: abs(self._corr(*pair)), reverse=True)
        charts.extend(self._config("scatter", a, b) for a, b in pairs)
        return charts[: self.max_charts]

    def select_distribution_charts(self, x=None, y=None):
        ''' Identifies suitable distribution charts (histograms, and box plots by group)'''
        self._check(x, y)
        if x is not None:
            if y is not None:
                return [self.validate_chart("boxplot", x, y)]
            return [self.validate_chart("histogram", x)]
        charts = [self._config("histogram", column) for column in self.analyzer.numeric_columns]
        return charts[: self.max_charts]

    def select_charts(self, purpose, x=None, y=None):
        ''' Runs the selection for one purpose: comparison, proportion, relationship or distribution'''
        methods = {
            "comparison": self.select_comparison_charts,
            "proportion": self.select_proportion_charts,
            "relationship": self.select_relationship_charts,
            "distribution": self.select_distribution_charts,
        }
        if purpose not in methods:
            raise InvalidChartError(
                f"Unknown purpose {purpose!r}.", hint=f"Choose one of {sorted(methods)}."
            )
        return methods[purpose](x, y)

    def _corr(self, a, b):
        value = self.data[a].corr(self.data[b])
        return 0.0 if value != value else value  # NaN -> 0

    # ----- manual selection -----
    def validate_chart(self, kind, x=None, y=None):
        ''' Validate the user's requested chart. Returns its configuration or raises InvalidChartError.'''
        if kind not in CHART_KINDS:
            raise InvalidChartError(
                f"Unknown chart kind {kind!r}.", hint=f"Choose one of {sorted(CHART_KINDS)}."
            )
        listed = None
        if kind == "heatmap" and isinstance(x, (list, tuple)):
            listed, x = list(x), None
            self._check(*listed)
        self._check(x, y)
        name = kind.capitalize()

        def need(column, role):
            if column is None:
                raise InvalidChartError(f"A {kind} chart needs {role}.", chart=name)

        def numeric(column, role):
            need(column, role)
            if not self._is_numeric(column):
                raise InvalidColumnError(
                    column,
                    reason=f"must be numeric for the {role} of a {kind} chart",
                    hint=f"Numeric columns: {self.analyzer.numeric_columns}",
                )

        def groups(column, role, limit):
            need(column, role)
            if not self._is_group(column, limit):
                raise InvalidColumnError(
                    column,
                    reason=f"must be a category with 2 to {limit} groups for the {role} of a {kind} chart",
                    hint=f"{column!r} has {self._n_groups(column)} different values. "
                    f"Suitable columns: {self._group_columns(limit)}",
                )

        if kind == "bar":
            groups(x, "x (groups)", MAX_BAR_GROUPS)
            if y is not None:
                numeric(y, "y (values)")
            return self._config(kind, x, y, agg="mean" if y is not None else "count")

        if kind == "pie":
            groups(x, "x (slices)", MAX_PIE_SLICES)
            if y is not None:
                numeric(y, "y (values)")
                if (self.data[y] < 0).any():
                    raise InvalidChartError(
                        f"Column {y!r} has negative values, which a pie chart cannot show.", chart="Pie"
                    )
            return self._config(kind, x, y, agg="sum" if y is not None else "count")

        if kind == "histogram":
            numeric(x, "x (values)")
            return self._config(kind, x)

        if kind == "boxplot":
            numeric(x, "x (values)")
            if y is not None:
                groups(y, "y (groups)", MAX_BAR_GROUPS)
            return self._config(kind, x, y)

        if kind == "scatter":
            numeric(x, "x")
            numeric(y, "y")
            return self._config(kind, x, y)

        # heatmap: uses the given columns, or every numeric column
        columns = listed or [c for c in (x, y) if c is not None] or self.analyzer.numeric_columns
        for column in columns:
            numeric(column, "columns")
        if len(columns) < 2:
            raise InvalidChartError("A heatmap needs at least two numeric columns.", chart="Heatmap")
        return self._config(kind, columns=columns)
