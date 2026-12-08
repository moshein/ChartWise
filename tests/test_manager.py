import pytest

from chartwise import Bar, ChartManager, Histogram, Pie
from chartwise.exceptions import InvalidChartError


def test_add_and_iterate():
    manager = ChartManager()
    bar = Bar({"a": 1, "b": 2})
    pie = Pie({"a": 1, "b": 2})
    manager.add_chart(bar).add_chart(pie)
    assert len(manager) == 2
    assert manager[0] is bar
    assert list(manager) == [bar, pie]


def test_layout_has_one_axes_per_chart():
    manager = ChartManager()
    for _ in range(3):
        manager.add_chart(Histogram([1, 2, 2, 3]))
    fig, axes = manager.create_layout()
    assert len(axes) == 3
    assert len([ax for ax in fig.axes if ax.get_visible()]) == 3


def test_save(tmp_path):
    manager = ChartManager().add_chart(Bar({"a": 1}))
    path = tmp_path / "charts.png"
    manager.save(str(path))
    assert path.exists() and path.stat().st_size > 0


def test_clear():
    manager = ChartManager().add_chart(Bar({"a": 1}))
    manager.clear()
    assert len(manager) == 0


def test_rejects_non_charts():
    with pytest.raises(InvalidChartError):
        ChartManager().add_chart("not a chart")


def test_empty_layout_raises():
    with pytest.raises(InvalidChartError):
        ChartManager().create_layout()
