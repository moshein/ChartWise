# ChartWise

**An object-oriented data visualization library for Python, built on pandas and matplotlib.**

Give it a `DataFrame` and ChartWise cleans the data, figures out what kind of
data each column holds, and draws the charts that fit it — or build each
chart yourself for full control.

**DS212 – Object-Oriented Programming** · **Final Project** · **2nd Year – DS2B**
**Version:** 0.1.0 · **Language:** Python 3.10+ · **License:** MIT

## Team Members

| Member | Module(s) |
|---|---|
| Gevi P. Canoy | Core workflow (`DataAnalyzer`, `WorkflowEngine`), documentation |
| Aljean Mae T. Galarpe | `ScatterPlot`, `TrendLine` |
| Oshein P. Montimor | `CorrHeatmap` |
| Adrian P. Sawanga | `ScatterPlot`, `TrendLine` |
| Nehemiah Timothy B. Villaren | `Supporting charts` / `core modules` |

## Quick Start

```bash
pip install -e .
```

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

See **[DOCS.md](DOCS.md)** for the full API reference, or `examples/demo.ipynb`
for a runnable walkthrough.

## Project Structure

```text
ChartWise/
│
├── src/chartwise/
│   ├── __init__.py
│   ├── explorer.py          # Explorer: the main entry point
│   ├── exceptions.py        # ChartwiseError and its subclasses
│   ├── utils.py             # shared validation helpers
│   ├── charts/
│   │   ├── base.py          # BasePlot (abstract base class)
│   │   ├── bar.py           # Bar
│   │   ├── pie.py           # Pie
│   │   ├── histogram.py     # Histogram
│   │   ├── boxplot.py       # Boxplot
│   │   ├── scatterplot.py   # ScatterPlot, TrendLine
│   │   └── correlation_heatmap.py  # CorrHeatmap
│   ├── core/
│   │   ├── cleaner.py       # DataCleaner
│   │   ├── analyzer.py      # DataAnalyzer
│   │   ├── selector.py      # ChartSelector
│   │   ├── manager.py       # ChartManager
│   │   └── workflow.py      # WorkflowEngine
│   └── datasets/
│       ├── penguins.py      # load_penguins()
│       ├── sales.py         # load_sales()
│       ├── student.py       # load_student()
│       └── data/            # bundled CSVs
│
├── tests/                   # pytest unit tests, one file per module
├── examples/demo.ipynb      # runnable usage walkthrough
├── scripts/make_sales_dataset.py
├── docs/images/             # charts referenced in README.md / DOCS.md
├── DOCS.md                  # full API reference
├── PUBLISHING.md            # notes on publishing to PyPI
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or later
- `matplotlib>=3.7`, `numpy>=1.24`, `pandas>=2.0` (installed automatically)

## Installation

From a clone of the repository:

```bash
git clone https://github.com/moshein/ChartWise.git
cd ChartWise
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -e . pytest
```

## Running the Tests

```bash
pytest
```

Each module (`charts`, `core`, `explorer`, `exceptions`, `datasets`) has its
own test file under `tests/`, so modules can be verified independently of
one another.

## What ChartWise Can Draw

| Class | Purpose | Input |
|---|---|---|
| `Bar` | Compare groups | dict of label → number |
| `Pie` | Show parts of a whole | dict of label → non-negative number |
| `Histogram` | Show the distribution of one variable | list/Series of numbers |
| `Boxplot` | Show spread, optionally per group | list of numbers, or dict of group → list |
| `ScatterPlot` | Show the relationship between two variables, with a trend line and outliers | two equal-length sequences of numbers |
| `CorrHeatmap` | Show correlations across a DataFrame's numeric columns | `pandas.DataFrame` |

All six inherit from the abstract `BasePlot` and share `plot()`, `display()`,
`save()` and `set_labels()`.

The `Explorer` class wraps `DataCleaner` → `DataAnalyzer` → `ChartSelector` →
`ChartManager` into one four-step workflow, so a chart type doesn't have to
be chosen by hand — see [DOCS.md](DOCS.md) for how columns are matched to charts.

Three toy datasets ship with the package: `load_penguins()`, `load_sales()`
(synthetic), and `load_student()`.

## OOP Design

- **Abstraction** — `BasePlot` is an `ABC` with an abstract `plot(ax)` method; every chart must implement its own drawing logic.
- **Encapsulation** — chart state (`_title`, `_data`, `_x_label`, …) is private, exposed only through read-only properties and `set_labels()`.
- **Inheritance & Polymorphism** — `Bar`, `Pie`, `Histogram`, `Boxplot`, `ScatterPlot` and `CorrHeatmap` all extend `BasePlot` and override `plot()`; any of them can be added to a `ChartManager` and drawn interchangeably.
- **Composition** — a `ScatterPlot` *has a* `TrendLine` rather than inheriting one.
- **Exception Handling** — invalid input raises a typed error from the `ChartwiseError` hierarchy (`InvalidDataError`, `InvalidChartError`, `InvalidChartDataError`, `InvalidColumnError`, `DataCleaningError`), each carrying a `hint` on how to fix it.

## Development Tools

| Tool | Purpose |
|---|---|
| Python | Application development |
| VS Code | Code editing and debugging |
| Git and GitHub | Version control and collaboration |
| pytest | Automated unit testing |
| setuptools / build / twine | Packaging and publishing to PyPI (see `PUBLISHING.md`) |

## License

MIT — see [LICENSE](LICENSE).