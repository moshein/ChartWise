import unittest

from chartwise.core.selector import ChartSelector

class TestChartSelector(unittest.TestCase):
    def setUp(self):
        '''
        Creates sample data for this test
        '''

        self.data = {
            "age": "continuous",
            "gender": "binary",
            "score": "continuous",
            "passed": "binary",
            "department": "categorical"
        }

        self.selector = ChartSelector(self.data)

    def test_get_applicable_charts(self):
        expected = ["bar", "boxplot"]

        self.assertEqual(self.selector.get_applicable_charts("comparison"), expected)

    def test_get_compatible_charts_all_compatible(self):
        charts = ["bar", "boxplot", "pie", "histogram", "scatterplot", "heatmap"]

        expected = ["bar", "boxplot", "pie", "histogram", "scatterplot", "heatmap"]

        self.assertEqual(self.selector.get_compatible_charts(charts), expected)

    def test_get_compatible_charts_binary_only(self):
        column_types = {
            "gender": "binary",
            "passed": "binary"
        }

        charts = ["bar", "boxplot", "pie", "histogram", "scatterplot", "heatmap"]

        expected = ["bar", "pie"]

        self.assertEqual(ChartSelector(column_types).get_compatible_charts(charts), expected)

    