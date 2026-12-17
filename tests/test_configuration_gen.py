import unittest

from chartwise.core.configuration_gen import ConfigurationGenerator
from chartwise.exceptions import InvalidChartError

class TestConfigurationGen(unittest.TestCase):
    def test_get_columns_by_type(self):
        column_types = {
            "age": "continuous",
            "gender": "binary",
            "score": "continuous",
            "department": "categorical"
        }

        expected = {
            "continuous": ["age", "score"],
            "binary": ["gender"],
            "categorical": ["department"]
        }

        self.assertEqual(ConfigurationGenerator(column_types).get_columns_by_type(), expected)

    def test_generate_bar_configuration(self):
        column_types = {
        "department": "categorical",
        "gender": "binary",
        "age": "continuous",
        "score": "continuous"
        }

        expected = [
        {
            "chart": "bar",
            "x": "department",
            "y": "age",
            "aggregation": "mean"
        },
        {
            "chart": "bar",
            "x": "department",
            "y": "score",
            "aggregation": "mean"
        },
        {
            "chart": "bar",
            "x": "gender",
            "y": "age",
            "aggregation": "mean"
        },
        {
            "chart": "bar",
            "x": "gender",
            "y": "score",
            "aggregation": "mean"
        }
        ]

        self.assertEqual(ConfigurationGenerator(column_types).generate_configuration("bar"), expected)

    def test_generate_bar_configuration_without_continuous(self):
        column_types = {
            "department": "categorical",
            "gender": "binary"
        }

        expected = [
            {
                "chart": "bar",
                "x": "department",
                "aggregation": "count"
            },
            {
                "chart": "bar",
                "x": "gender",
                "aggregation": "count"
            }
        ]

        generator = ConfigurationGenerator(column_types)
        result = generator.generate_configuration("bar")

        self.assertEqual(result, expected)

    def test_generate_boxplot_configuration_with_grouping(self):
        column_types = {
            "department": "categorical",
            "gender": "binary",
            "study_hours": "continuous",
            "exam_score": "continuous"
        }

        generator = ConfigurationGenerator(column_types)

        expected = [
            {"chart": "boxplot", "x": "department", "y": "study_hours"},
            {"chart": "boxplot", "x": "department", "y": "exam_score"},
            {"chart": "boxplot", "x": "gender", "y": "study_hours"},
            {"chart": "boxplot", "x": "gender", "y": "exam_score"}
        ]

        result = generator.generate_configuration("boxplot")

        self.assertEqual(result, expected)


    def test_generate_boxplot_configuration_without_grouping(self):
        column_types = {
            "study_hours": "continuous",
            "exam_score": "continuous"
        }

        generator = ConfigurationGenerator(column_types)

        expected = [
            {"chart": "boxplot", "y": "study_hours"},
            {"chart": "boxplot", "y": "exam_score"}
        ]

        result = generator.generate_configuration("boxplot")

        self.assertEqual(result, expected)

    def test_generate_scatterplot_configuration(self):
        column_types = {
            "age": "continuous",
            "study_hours": "continuous",
            "exam_score": "continuous",
            "gender": "binary"
        }

        generator = ConfigurationGenerator(column_types)

        expected = [
            {"chart": "scatterplot", "x": "age", "y": "study_hours"},
            {"chart": "scatterplot", "x": "age", "y": "exam_score"},
            {"chart": "scatterplot", "x": "study_hours", "y": "exam_score"}
        ]

        result = generator.generate_configuration("scatterplot")

        self.assertEqual(result, expected)

    def test_generate_heatmap_configuration(self):
        column_types = {
            "age": "continuous",
            "study_hours": "continuous",
            "exam_score": "continuous",
            "gender": "binary",
            "department": "categorical"
        }

        generator = ConfigurationGenerator(column_types)

        expected = [
            {
                "chart": "heatmap",
                "columns": ["age", "study_hours", "exam_score"],
                "method": "pearson"
            }
        ]

        result = generator.generate_configuration("heatmap")

        self.assertEqual(result, expected)

    def test_generate_heatmap_configuration_with_one_continuous(self):
        column_types = {
            "age": "continuous",
            "gender": "binary"
        }

        generator = ConfigurationGenerator(column_types)

        expected = []

        result = generator.generate_configuration("heatmap")

        self.assertEqual(result, expected)

    def test_invalid_chart(self):
        column_types = {
            "age": "continuous",
            "score": "continuous"
        }

        generator = ConfigurationGenerator(column_types)

        with self.assertRaises(InvalidChartError):
            generator.generate_configuration("donut")