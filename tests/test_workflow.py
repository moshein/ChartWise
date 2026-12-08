import pandas as pd

from chartwise import Bar, Boxplot, CorrHeatmap, Histogram, Pie, ScatterPlot, WorkflowEngine


def test_cleans_before_analysing():
    data = pd.DataFrame({"a": [1, 1, 2, 3], "b": ["x", "x", "y", "z"], "empty": [None] * 4})
    engine = WorkflowEngine(data)
    assert list(engine.data.columns) == ["a", "b"]
    assert len(engine.data) == 3


def test_clean_can_be_turned_off():
    data = pd.DataFrame({"a": [1, 1, 2]})
    assert len(WorkflowEngine(data, clean=False).data) == 3


def test_build_each_kind(small_df):
    engine = WorkflowEngine(small_df)
    build = engine.build_chart
    assert isinstance(build({"kind": "bar", "x": "group"}), Bar)
    assert isinstance(build({"kind": "pie", "x": "flag"}), Pie)
    assert isinstance(build({"kind": "histogram", "x": "age"}), Histogram)
    assert isinstance(build({"kind": "boxplot", "x": "height", "y": "group"}), Boxplot)
    assert isinstance(build({"kind": "scatter", "x": "height", "y": "weight"}), ScatterPlot)
    assert isinstance(build({"kind": "heatmap"}), CorrHeatmap)


def test_bar_shows_group_means(small_df):
    bar = WorkflowEngine(small_df).build_chart({"kind": "bar", "x": "group", "y": "weight"})
    assert bar._data == {"a": 31 / 3, "b": 74 / 3, "c": 31.5}


def test_run_returns_manager(small_df):
    manager = WorkflowEngine(small_df).run("distribution")
    assert len(manager) == 3
