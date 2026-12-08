# ChartWise Documentation

**chartwise** is an object-oriented data visualization library for Python, built on
[pandas](https://pandas.pydata.org/) and [matplotlib](https://matplotlib.org/).
Give it a DataFrame and it cleans the data, works out what kind of data each column
holds, and draws the charts that suit it. You can also build each chart yourself.

> DS212 – Object-Oriented Programming · Final Project · DS2B Group 8
> Version **0.1.0** · Python **3.10+** · MIT License

---

## Contents

1. [Installation](#1-installation)
2. [Quick start](#2-quick-start)
3. [The Explorer](#3-the-explorer)
4. [Charts](#4-charts)
5. [Core classes](#5-core-classes)
6. [Built-in datasets](#6-built-in-datasets)
7. [Exceptions](#7-exceptions)
8. [How it fits together](#8-how-it-fits-together)
9. [OOP concepts used](#9-oop-concepts-used)
10. [Running the tests](#10-running-the-tests)

---

## 1. Installation

From GitHub (no ZIP download needed):

```bash
pip install git+https://github.com/moshein/ChartWise.git
```

For development, from a clone of the repository:

```bash
git clone https://github.com/moshein/ChartWise.git
cd ChartWise
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -e . pytest
```

Dependencies (installed automatically): `matplotlib>=3.7`, `numpy>=1.24`, `pandas>=2.0`.

---

## 2. Quick start

```python
from chartwise import Explorer
from chartwise.datasets import load_penguins

explorer = Explorer(load_penguins())

explorer.compare(x="species", y="body_mass_g")   # bar chart + box plot
explorer.proportion(x="island")                  # pie chart
explorer.relationships()                         # correlation heatmap + scatter plots
explorer.distribution(x="body_mass_g")           # histogram
explorer.explore()                               # everything the data supports
```

![Comparison charts](docs/images/compare.png)

---

## 3. The Explorer

`Explorer` is the main entry point. It runs the whole workflow for you.

```python
Explorer(data, clean=True, max_charts=4, show=True)
```

| Parameter | Meaning |
|---|---|
| `data` | A pandas `DataFrame`. |
| `clean` | Remove empty rows, empty columns and duplicate rows first. |
| `max_charts` | Most charts per purpose when columns are chosen automatically. |
| `show` | Display charts straight away. Use `show=False` to only build them (e.g. to save them). |

### Methods

Every chart method takes optional `x`, `y` and `kind` arguments. Leave them out and
chartwise picks suitable columns; give them and chartwise checks that they suit the chart.
Each method returns a [`ChartManager`](#chartmanager) holding the charts.

| Method | What it shows | Charts |
|---|---|---|
| `compare(x=None, y=None, kind=None)` | Differences between groups | Bar chart (count or average), box plot |
| `proportion(x=None, y=None, kind=None)` | Parts of a whole | Pie chart |
| `relationships(x=None, y=None, kind=None)` | How numeric columns move together | Correlation heatmap, scatter plots |
| `distribution(x=None, y=None, kind=None)` | How values are spread | Histogram, box plot by group |
| `plot(kind, x=None, y=None)` | One chart you name | Any `kind` below |
| `explore(include=None)` | All of the above | Returns `{purpose: ChartManager}` |

Every method above also accepts `show=True/False` to override the setting for one call.

Chart `kind` values: `"bar"`, `"pie"`, `"histogram"`, `"boxplot"`, `"scatter"`, `"heatmap"`.

| Property / method | Returns |
|---|---|
| `explorer.data` | The cleaned DataFrame (a copy). |
| `explorer.column_types` | `{column: "binary" / "continuous" / "categorical" / "other"}` |
| `explorer.summary()` | Type, dtype, unique count and missing count of every column. |
| `explorer.cleaning_report()` | What the cleaning step removed. |

### Examples

```python
from chartwise import Explorer
from chartwise.datasets import load_penguins, load_sales

explorer = Explorer(load_penguins(), show=False)

charts = explorer.compare(x="species", y="body_mass_g")
charts.save("species_mass.png")                 # all charts in one image
charts[0].save("species_mass_bar.png")          # just the bar chart

explorer.plot("scatter", x="bill_length_mm", y="bill_depth_mm").display()
explorer.distribution(x="flipper_length_mm", y="species").display()

results = Explorer(load_sales(), show=False).explore(include=["proportion", "relationship"])
results["relationship"].display()
```

![Relationship charts of the sales data](docs/images/relationships.png)

### Which columns are used?

| Column type | How it is detected | Used for |
|---|---|---|
| `binary` | Exactly 2 different values | Grouping (bar, pie, box plot) |
| `categorical` | Text or category values | Grouping: bar (≤ 15 groups), pie (≤ 8 slices) |
| `continuous` | Numbers with more than 2 different values | Values: histogram, scatter, heatmap, averages |
| `other` | Dates, or a column with a single value | Not charted automatically |

---

## 4. Charts

All charts inherit from `BasePlot`, so they share these members:

| Member | Description |
|---|---|
| `plot(ax=None)` | Draws the chart; on a new figure, or on the matplotlib `ax` you give. Returns `(fig, ax)`. |
| `display()` | Shows the chart. |
| `save(filename)` | Saves the chart as an image and returns the file name. |
| `set_labels(x_label=None, y_label=None, caption=None)` | Sets axis labels and a caption. Returns the chart, so calls can be chained. |
| `title`, `x_label`, `y_label`, `caption` | Read the chart's text (`title` can also be set). |
| `len(chart)` | Number of data points. |
| `chart_a < chart_b` | Compares charts by number of data points. |

### Bar

```python
Bar(data, title="Bar Chart", horizontal=False)
```
`data` is a dict of label → number.

```python
from chartwise import Bar
Bar({"Adelie": 152, "Chinstrap": 68, "Gentoo": 124}, title="Penguins per species").display()
```

### Pie

```python
Pie(data, title="Pie Chart")
```
`data` is a dict of label → non-negative number (at least one above zero).

```python
from chartwise import Pie
Pie({"Biscoe": 168, "Dream": 124, "Torgersen": 52}, title="Penguins per island").display()
```

![Pie charts](docs/images/proportion.png)

### Histogram

```python
Histogram(data, title="Histogram", bins=10)
```
`data` is a list (or pandas Series) of numbers. Change the number of bars with
`configure_bins(bins)`; read it with `.bins`.

```python
from chartwise import Histogram
Histogram([3.2, 3.8, 4.1, 4.4, 4.9, 5.0, 5.3], title="Body mass (kg)", bins=4).display()
```

### Boxplot

```python
Boxplot(data, title="Box Plot")
```
`data` is a list of numbers (one box) or a dict of group → list of numbers (one box per group).

| Member | Description |
|---|---|
| `groups` | Group names, one per box. |
| `summary()` | `{group: {"min", "q1", "median", "q3", "max"}}` |

```python
from chartwise import Boxplot
box = Boxplot({"Adelie": [3.7, 3.8, 3.25], "Gentoo": [4.5, 5.7, 4.45]}, title="Mass by species")
print(box.summary())
box.display()
```

![Box plot](docs/images/distribution.png)

### ScatterPlot and TrendLine

```python
ScatterPlot(x, y, title="Scatter Plot", xlabel="x", ylabel="y")
```
`x` and `y` are equal-length sequences of numbers (lists, NumPy arrays or pandas columns).

| Member | Description |
|---|---|
| `correlation()` | Pearson correlation, from -1 to 1. |
| `describe_correlation()` | In words, e.g. `"strong positive"`. |
| `get_trendline()` | The best-fit `TrendLine` (`slope`, `intercept`, `predict(x)`). |
| `find_outliers()` | Points whose y is more than 2 standard deviations from the mean. |
| `plot(ax=None, show_trendline=True, show_outliers=True)` | Draws the points, trend line and circled outliers. |
| `get_x()`, `get_y()` | Copies of the data. |

```python
from chartwise import ScatterPlot
plot = ScatterPlot([1, 2, 3, 4, 5], [2.1, 3.9, 6.2, 7.8, 10.1], xlabel="hours", ylabel="score")
print(plot.describe_correlation())    # strong positive
print(plot.get_trendline())           # y = 1.99x + 0.05
plot.display()
```

### CorrHeatmap

```python
CorrHeatmap(data, title="Correlation Heatmap", annotate=True)
```
`data` is a DataFrame; only numeric columns that vary are used (at least two are needed).

| Member | Description |
|---|---|
| `columns` | Numeric columns used. |
| `calculate_correlation()` | The correlation matrix (a DataFrame). |
| `strongest_pairs(n=3)` | `[(column_a, column_b, r), ...]`, strongest first. |

```python
from chartwise import CorrHeatmap
from chartwise.datasets import load_sales
heatmap = CorrHeatmap(load_sales())
print(heatmap.strongest_pairs(2))
heatmap.save("sales_heatmap.png")
```

---

## 5. Core classes

These are what `Explorer` uses inside. You can use them directly for more control.

### DataCleaner

```python
DataCleaner(data)
```
Never changes the original DataFrame.

| Member | Description |
|---|---|
| `clean(remove_duplicates=True)` | Runs every step and returns the cleaned DataFrame. |
| `remove_empty_rows()`, `remove_empty_columns()`, `remove_duplicates()` | Single steps. |
| `identify_duplicates()` | Rows that repeat an earlier row. |
| `check_missing_values()` | Missing values per column (only columns that have some). |
| `get_cleaning_report()` | Dict: rows/columns before and after, what was removed, each step. |
| `original_data`, `cleaned_data`, `steps` | Read-only copies. |

Raises `DataCleaningError` if a step would leave no data.

### DataAnalyzer

```python
DataAnalyzer(data)
```

| Member | Description |
|---|---|
| `identify_types()` | `{column: type}` (see [column types](#which-columns-are-used)). |
| `column_type(name)` | Type of one column. |
| `get_columns(*types)` | Columns of the given types, e.g. `get_columns("binary", "categorical")`. |
| `numeric_columns`, `group_columns` | Continuous columns; binary + categorical columns. |
| `get_summary()` | Type, dtype, unique and missing counts per column. |
| `get_column_info(column)`, `count_unique(column)` | Statistics / unique count of one column (name or Series). |

### ChartSelector

```python
ChartSelector(analyzer, max_charts=4)
```
Returns chart *configurations*: dicts such as
`{"kind": "bar", "x": "species", "y": "body_mass_g", "purpose": "comparison"}`.

| Member | Description |
|---|---|
| `select_comparison_charts(x=None, y=None)` | Bar charts and box plots across groups. |
| `select_proportion_charts(x=None, y=None)` | Pie charts. |
| `select_relationship_charts(x=None, y=None)` | Heatmap, then the most correlated scatter plots. |
| `select_distribution_charts(x=None, y=None)` | Histograms, or a box plot by group. |
| `select_charts(purpose, x=None, y=None)` | Any of the above by name. |
| `validate_chart(kind, x=None, y=None)` | Checks a requested chart; raises a helpful error if it does not fit. |

### ChartManager

```python
ChartManager(figsize=None, max_columns=2)
```
Holds several charts and draws them together in one grid figure.
Works like a list: `len(manager)`, `manager[0]`, `for chart in manager`.

| Member | Description |
|---|---|
| `add_chart(chart)` | Adds any chart. Returns the manager (chainable). |
| `create_layout()` | Draws all charts; returns `(fig, axes)`. |
| `display()`, `save(filename="charts.png")` | Shows / saves all charts together. |
| `clear()` | Removes every chart. |

```python
from chartwise import Bar, ChartManager, Histogram
manager = ChartManager()
manager.add_chart(Bar({"a": 3, "b": 5})).add_chart(Histogram([1, 2, 2, 3, 3, 3]))
manager.save("two_charts.png")
```

### WorkflowEngine

```python
WorkflowEngine(data, clean=True, max_charts=4)
```

| Member | Description |
|---|---|
| `cleaner`, `analyzer`, `selector`, `data` | The parts of the workflow and the cleaned data. |
| `select(purpose, x=None, y=None, kind=None)` | Chart configurations for a purpose (or one validated `kind`). |
| `build_chart(config)` | Turns one configuration into a chart object. |
| `build_charts(configs)` | Turns several into a `ChartManager`. |
| `run(purpose, x=None, y=None, kind=None)` | `select` + `build_charts` in one call. |

---

## 6. Built-in datasets

```python
from chartwise.datasets import load_penguins, load_sales, load_student
```

| Loader | Rows × columns | Good for |
|---|---|---|
| `load_penguins(dropna=False)` | 344 × 8 | Species/island comparisons, body measurements |
| `load_sales()` | 600 × 12 | Revenue by region/category, revenue vs. profit |
| `load_student(subject="math")` | 395 × 33 (`"portuguese"`: 649 × 33) | Grades, study habits, family background |

**Penguins** – `species`, `island`, `bill_length_mm`, `bill_depth_mm`, `flipper_length_mm`,
`body_mass_g`, `sex`, `year`. 11 rows have missing values; `dropna=True` removes them.
Source: Horst, Hill & Gorman (2020), *palmerpenguins*, CC0.

**Sales** (synthetic) – `order_id`, `order_date`, `region`, `customer_segment`, `category`,
`product`, `unit_price`, `quantity`, `discount`, `revenue`, `profit`, `payment_method`.

**Student** – 33 columns including `school`, `sex`, `age`, `study_time`, `past_failures`,
`absences`, `grade_1`, `grade_2`, `final_grade`; short codes are spelled out and yes/no
columns are `bool`. Source: Cortez (2008), UCI *Student Performance*, CC BY 4.0.

Run `help(load_student)` for the full column descriptions.

---

## 7. Exceptions

Every error chartwise raises on purpose is a `ChartwiseError`, so one `except` catches them all.
Many errors also carry a `hint` explaining how to fix the problem.

```
Exception
└── ChartwiseError                 (VizliteError is an old alias)
    ├── InvalidDataError           also a ValueError: not a DataFrame, empty data, bad option
    │   └── InvalidChartDataError
    ├── InvalidChartError          unknown chart kind, chart unsuitable for the columns
    │   └── InvalidChartDataError  empty / non-numeric / mismatched chart values
    ├── InvalidColumnError         missing column (suggests close names) or wrong column type
    └── DataCleaningError          cleaning left no data
```

```python
import chartwise
from chartwise import Explorer
from chartwise.datasets import load_penguins

explorer = Explorer(load_penguins(), show=False)
try:
    explorer.compare(x="speces")
except chartwise.ChartwiseError as error:
    print(error)
# Column(s) not found: ['speces']. Hint: Did you mean 'species'?
```

| Exception | Extra properties |
|---|---|
| `ChartwiseError` | `message`, `hint` |
| `InvalidChartError` | `chart` |
| `InvalidChartDataError` | `parameter` (which argument was wrong) |
| `InvalidColumnError` | `missing_columns`, `available_columns`, `reason`, `suggestions`; supports `len()` and `in` |
| `DataCleaningError` | `step`, `rows_before`, `rows_after`, `rows_removed` |

---

## 8. How it fits together

```
Explorer ──► WorkflowEngine
               1. DataCleaner    removes empty rows/columns and duplicates
               2. DataAnalyzer   labels each column binary / continuous / categorical
               3. ChartSelector  picks suitable charts (or validates the requested one)
               4. build charts ─► Bar · Pie · Histogram · Boxplot · ScatterPlot · CorrHeatmap
                                   └── all collected in a ChartManager ─► display() / save()
```

Package layout:

```
src/chartwise/
├── __init__.py          public classes and __version__
├── explorer.py          Explorer
├── exceptions.py        exception hierarchy
├── utils.py             validation helpers
├── charts/              BasePlot and the six chart classes
├── core/                DataCleaner, DataAnalyzer, ChartSelector, ChartManager, WorkflowEngine
└── datasets/            loaders and the bundled CSV files
```

---

## 9. OOP concepts used

| Concept | Where |
|---|---|
| **Abstraction** | `BasePlot` is an abstract base class: every chart must implement `plot()`. |
| **Inheritance** | `Bar`, `Pie`, `Histogram`, `Boxplot`, `ScatterPlot`, `CorrHeatmap` extend `BasePlot`; the exceptions extend `ChartwiseError`. |
| **Polymorphism** | `ChartManager` calls `chart.plot(ax)` on any chart without knowing its type. |
| **Encapsulation** | Data is stored in `_private` attributes and exposed through read-only properties (`title`, `bins`, `cleaned_data`, ...). |
| **Composition** | `ScatterPlot` has a `TrendLine`; `WorkflowEngine` has a cleaner, analyzer and selector; `Explorer` has a `WorkflowEngine`. |
| **Dunder methods** | `__len__`, `__repr__`, `__lt__`, `__eq__`, `__iter__`, `__getitem__`, `__contains__`, `__str__`. |
| **Exception handling** | Custom exception hierarchy with hints and extra details. |

---

## 10. Running the tests

```bash
pip install -e . pytest
pytest
```

The test suite covers every module (`tests/test_*.py`). A walkthrough notebook is in
[`examples/demo.ipynb`](examples/demo.ipynb).
