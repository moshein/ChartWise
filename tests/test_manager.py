
import unittest
import pandas as pd
import matplotlib.pyplot as plt
from unittest.mock import patch

from chartwise.core.manager import ChartManager

from chartwise.charts.bar import Bar
from chartwise.charts.pie import Pie
from chartwise.charts.histogram import Histogram
from chartwise.charts.boxplot import Boxplot
from chartwise.charts.scatterplot import ScatterPlot
from chartwise.charts.correlation_heatmap import CorrHeatmap


class TestChartManager(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "department": ["IT", "HR", "IT", "HR"],
            "study_hours": [2, 4, 6, 8],
            "exam_score": [70, 80, 85, 90]
        })

        self.manager = ChartManager(self.data)

    def test_prepare_bar(self):
        config = {
            "chart": "bar",
            "x": "department",
            "y": "study_hours",
            "aggregation": "mean"
        }

        expected = {
            "IT": 4.0,
            "HR": 6.0
        }

        self.assertEqual(
            self.manager.prepare_data(config),
            expected
        )

    def test_prepare_bar_without_y(self):
        config = {
            "chart": "bar",
            "x": "department",
            "aggregation": "count"
        }

        expected = {
            "IT": 2,
            "HR": 2
        }

        self.assertEqual(
            self.manager.prepare_data(config),
            expected
        )

    def test_prepare_pie(self):
        config = {
            "chart": "pie",
            "x": "department",
            "aggregation": "count"
        }

        expected = {
            "IT": 2,
            "HR": 2
        }

        self.assertEqual(
            self.manager.prepare_data(config),
            expected
        )

    def test_prepare_histogram(self):
        config = {
            "chart": "histogram",
            "x": "study_hours"
        }

        expected = [2, 4, 6, 8]

        self.assertEqual(
            self.manager.prepare_data(config),
            expected
        )

    def test_prepare_boxplot_with_grouping(self):
        config = {
            "chart": "boxplot",
            "x": "department",
            "y": "study_hours"
        }

        expected = {
            "HR": [4, 8],
            "IT": [2, 6]
        }

        self.assertEqual(
            self.manager.prepare_data(config),
            expected
        )

    def test_prepare_boxplot_without_grouping(self):
        config = {
            "chart": "boxplot",
            "y": "study_hours"
        }

        expected = [2, 4, 6, 8]

        self.assertEqual(
            self.manager.prepare_data(config),
            expected
        )

    def test_prepare_scatterplot(self):
        config = {
            "chart": "scatterplot",
            "x": "study_hours",
            "y": "exam_score"
        }

        expected = {
            "x": [2, 4, 6, 8],
            "y": [70, 80, 85, 90]
        }

        self.assertEqual(
            self.manager.prepare_data(config),
            expected
        )

    def test_prepare_heatmap(self):
        config = {
            "chart": "heatmap",
            "columns": ["study_hours", "exam_score"],
            "method": "pearson"
        }

        expected = self.data[
            ["study_hours", "exam_score"]
        ]

        pd.testing.assert_frame_equal(
            self.manager.prepare_data(config),
            expected
        )

    def test_create_bar(self):
        config = {
            "chart": "bar",
            "x": "department",
            "y": "study_hours",
            "aggregation": "mean"
        }

        chart = self.manager.create_chart(config)

        self.assertIsInstance(chart, Bar)


    def test_create_scatterplot(self):
        config = {
            "chart": "scatterplot",
            "x": "study_hours",
            "y": "exam_score"
        }

        chart = self.manager.create_chart(config)

        self.assertIsInstance(chart, ScatterPlot)


    def test_create_heatmap(self):
        config = {
            "chart": "heatmap",
            "columns": ["study_hours", "exam_score"],
            "method": "pearson"
        }

        chart = self.manager.create_chart(config)

        self.assertIsInstance(chart, CorrHeatmap)

    def test_add_chart_from_config(self):
        config = {
            "chart": "bar",
            "x": "department",
            "y": "study_hours",
            "aggregation": "mean"
        }

        result = self.manager.add_chart_from_config(config)

        self.assertEqual(len(self.manager), 1)
        self.assertIsInstance(self.manager[0], Bar)
        self.assertIs(result, self.manager)

    def test_create_layout(self):
        config = {
            "chart": "bar",
            "x": "department",
            "y": "study_hours",
            "aggregation": "mean"
        }

        self.manager.add_chart_from_config(config)

        fig, axes = self.manager.create_layout()

        self.assertIsNotNone(fig)
        self.assertEqual(len(axes), 1)

        plt.close(fig)

    def test_clear(self):
        config = {
            "chart": "bar",
            "x": "department",
            "y": "study_hours",
            "aggregation": "mean"
        }

        self.manager.add_chart_from_config(config)
        self.manager.clear()

        self.assertEqual(len(self.manager), 0)


    def test_save(self):
        config = {
            "chart": "bar",
            "x": "department",
            "y": "study_hours",
            "aggregation": "mean"
        }

        self.manager.add_chart_from_config(config)

        filename = "test_charts.png"

        result = self.manager.save(filename)

        self.assertEqual(result, filename)

    def test_display(self):
        config = {
            "chart": "bar",
            "x": "department",
            "y": "study_hours",
            "aggregation": "mean"
        }

        self.manager.add_chart_from_config(config)

        with patch("matplotlib.pyplot.show") as mock_show:
            self.manager.display()
            mock_show.assert_called_once()