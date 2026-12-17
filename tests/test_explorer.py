
import unittest
import pandas as pd

from chartwise.explorer import Explorer
from chartwise.core.workflow import WorkflowEngine
from chartwise.core.manager import ChartManager


class TestExplorer(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "department": ["IT", "HR", "IT", "HR"],
            "study_hours": [2, 4, 6, 8],
            "exam_score": [70, 80, 85, 90],
            "passed": [1, 1, 1, 0]
        })

        self.explorer = Explorer(self.data, show=False)

    def test_initialization(self):
        self.assertIsInstance(self.explorer._engine, WorkflowEngine)
        self.assertFalse(self.explorer._show)

    def test_data_property(self):
        self.assertTrue(self.explorer.data.equals(self.data))

    def test_data_returns_copy(self):
        returned_data = self.explorer.data
        returned_data.drop(columns=["department"], inplace=True)

        self.assertIn("department", self.explorer.data.columns)

    def test_column_types(self):
        expected = {
            "department": "binary",
            "study_hours": "continuous",
            "exam_score": "continuous",
            "passed": "binary"
        }

        self.assertEqual(self.explorer.column_types, expected)

    def test_compare(self):
        manager = self.explorer.compare()
        self.assertIsInstance(manager, ChartManager)
        self.assertGreater(len(manager), 0)

    def test_proportion(self):
        manager = self.explorer.proportion()
        self.assertIsInstance(manager, ChartManager)
        self.assertGreater(len(manager), 0)

    def test_relationships(self):
        manager = self.explorer.relationships()
        self.assertIsInstance(manager, ChartManager)
        self.assertGreater(len(manager), 0)

    def test_distribution(self):
        manager = self.explorer.distribution()
        self.assertIsInstance(manager, ChartManager)
        self.assertGreater(len(manager), 0)

    def test_explore(self):
        results = self.explorer.explore()

        self.assertIsInstance(results, dict)
        self.assertGreater(len(results), 0)

        for manager in results.values():
            self.assertIsInstance(manager, ChartManager)

    def test_explore_selected_features(self):
        results = self.explorer.explore(
            include=["comparison", "proportion"]
        )

        self.assertEqual(
            set(results.keys()),
            {"comparison", "proportion"}
        )

    def test_explore_invalid_feature(self):
        with self.assertRaises(ValueError):
            self.explorer.explore(include=["invalid"])

    def test_explore_empty_include(self):
        results = self.explorer.explore(include=[])

        self.assertEqual(results, {})


if __name__ == "__main__":
    unittest.main()
