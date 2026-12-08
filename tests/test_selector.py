import pytest

from chartwise import ChartSelector, DataAnalyzer
from chartwise.exceptions import InvalidChartError, InvalidColumnError


@pytest.fixture
def selector(small_df):
    return ChartSelector(DataAnalyzer(small_df))


def kinds(configs):
    return [config["kind"] for config in configs]


def test_compare_with_group_and_number(selector):
    configs = selector.select_comparison_charts("group", "height")
    assert kinds(configs) == ["bar", "boxplot"]
    assert configs[1]["x"] == "height" and configs[1]["y"] == "group"


def test_compare_swaps_columns_given_the_wrong_way(selector):
    configs = selector.select_comparison_charts("height", "group")
    assert configs[0]["x"] == "group"


def test_compare_automatic_respects_max_charts(small_df):
    selector = ChartSelector(DataAnalyzer(small_df), max_charts=3)
    assert len(selector.select_comparison_charts()) == 3


def test_proportion_picks_group_columns(selector):
    configs = selector.select_proportion_charts()
    assert kinds(configs) == ["pie", "pie"]
    assert {config["x"] for config in configs} == {"group", "flag"}


def test_relationship_automatic_starts_with_heatmap(selector):
    configs = selector.select_relationship_charts()
    assert configs[0]["kind"] == "heatmap"
    assert set(kinds(configs[1:])) == {"scatter"}


def test_relationship_for_one_column_pairs_it_with_others(selector):
    configs = selector.select_relationship_charts(x="height")
    assert all(config["x"] == "height" for config in configs)
    assert len(configs) == 2


def test_distribution(selector):
    assert kinds(selector.select_distribution_charts()) == ["histogram"] * 3
    assert kinds(selector.select_distribution_charts("height", "group")) == ["boxplot"]


def test_validate_chart_accepts_good_requests(selector):
    assert selector.validate_chart("scatter", "height", "weight")["purpose"] == "relationship"
    assert selector.validate_chart("pie", "group")["agg"] == "count"
    assert selector.validate_chart("heatmap", ["height", "weight"])["columns"] == ["height", "weight"]


def test_validate_chart_rejects_unsuitable_columns(selector):
    with pytest.raises(InvalidColumnError):
        selector.validate_chart("pie", "height")
    with pytest.raises(InvalidColumnError):
        selector.validate_chart("histogram", "group")
    with pytest.raises(InvalidChartError):
        selector.validate_chart("scatter", "height")


def test_validate_chart_rejects_unknown_kind(selector):
    with pytest.raises(InvalidChartError) as info:
        selector.validate_chart("violin", "height")
    assert "Choose one of" in info.value.hint


def test_unknown_column(selector):
    with pytest.raises(InvalidColumnError):
        selector.select_comparison_charts("groop")


def test_unknown_purpose(selector):
    with pytest.raises(InvalidChartError):
        selector.select_charts("trend")
