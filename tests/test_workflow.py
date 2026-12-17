import unittest
import pandas as pd

from chartwise.core.workflow import WorkflowEngine
from chartwise.core.manager import ChartManager


class TestWorkflowEngine(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "department": ["IT", "HR", "IT", "HR"],
            "study_hours": [2, 4, 6, 8],
            "exam_score": [70, 80, 85, 90],
            "passed": [1, 1, 1, 0]
        })

        self.workflow = WorkflowEngine(self.data)   

    def test_initialization(self):
        self.assertIsInstance(self.workflow.analyzer, object)
        self.assertIsInstance(self.workflow.selector, object)
        self.assertIsInstance(self.workflow.config_generator, object)
        self.assertIsInstance(self.workflow.manager, ChartManager)

    def test_column_types(self):
        expected = {
            "department": "binary",
            "study_hours": "continuous",
            "exam_score": "continuous",
            "passed": "binary"
        }

        self.assertEqual(self.workflow.column_types, expected)

    def test_run_comparison(self):
        manager = self.workflow.run("comparison")

        self.assertIsInstance(manager, ChartManager)
        self.assertGreater(len(manager), 0)

    def test_run_distribution(self):
        manager = self.workflow.run("distribution")
        self.assertIsInstance(manager, ChartManager)
        self.assertGreater(len(manager), 0)


    def test_run_relationship(self):
        manager = self.workflow.run("relationship")
        self.assertIsInstance(manager, ChartManager)
        self.assertGreater(len(manager), 0)


    def test_run_proportion(self):
        manager = self.workflow.run("proportion")
        self.assertIsInstance(manager, ChartManager)
        self.assertGreater(len(manager), 0)

    def test_invalid_feature(self):
        with self.assertRaises(ValueError):
            self.workflow.run("something")

    def test_repeated_runs(self):
        first_manager = self.workflow.run("comparison")
        second_manager = self.workflow.run("distribution")

        self.assertIsNot(first_manager, second_manager)