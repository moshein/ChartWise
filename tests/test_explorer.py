import pandas as pd
import pytest

from chartwise import ChartManager, Explorer
from chartwise.datasets import load_penguins, load_sales, load_student
from chartwise.exceptions import ChartwiseError, InvalidColumnError, InvalidDataError


@pytest.fixture
def explorer():
    return Explorer(load_penguins(), show=False)


def names(manager):
    return [type(chart).__name__ for chart in manager]


def test_compare(explorer):
    assert names(explorer.compare(x="species", y="body_mass_g")) == ["Bar", "Boxplot"]


def test_proportion(explorer):
    manager = explorer.proportion(x="island")
    assert names(manager) == ["Pie"]


def test_relationships(explorer):
    assert names(explorer.relationships(x="bill_length_mm", y="flipper_length_mm")) == ["ScatterPlot"]


def test_distribution(explorer):
    assert names(explorer.distribution(x="body_mass_g")) == ["Histogram"]
    assert names(explorer.distribution(x="body_mass_g", y="sex")) == ["Boxplot"]


def test_kind_is_checked(explorer):
    assert names(explorer.compare(x="island", kind="bar")) == ["Bar"]
    with pytest.raises(InvalidColumnError):
        explorer.plot("pie", x="body_mass_g")


def test_explore_every_dataset():
    for loader in (load_penguins, load_sales, load_student):
        results = Explorer(loader(), show=False).explore()
        assert set(results) == {"comparison", "proportion", "relationship", "distribution"}
        assert all(isinstance(manager, ChartManager) and len(manager) for manager in results.values())


def test_explore_include(explorer):
    assert set(explorer.explore(include="proportion")) == {"proportion"}


def test_explore_skips_purposes_without_charts():
    data = pd.DataFrame({"a": [1.0, 2.0, 3.5], "b": [2.0, 1.0, 4.0]})
    assert set(Explorer(data, show=False).explore()) == {"relationship", "distribution"}


def test_save_result(explorer, tmp_path):
    path = tmp_path / "compare.png"
    explorer.compare(x="species").save(str(path))
    assert path.exists()


def test_summary_and_report(explorer):
    assert explorer.column_types["sex"] == "binary"
    assert explorer.summary()["species"]["unique_count"] == 3
    assert explorer.cleaning_report()["rows_removed"] == 0


def test_typo_in_column_name(explorer):
    with pytest.raises(ChartwiseError) as info:
        explorer.compare(x="speces")
    assert "species" in str(info.value)


def test_rejects_non_dataframe():
    with pytest.raises(InvalidDataError):
        Explorer({"a": [1, 2]})
