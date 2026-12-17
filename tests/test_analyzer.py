import unittest

import pandas as pd

from chartwise.core.analyzer import DataAnalyzer

class TestDataAnalyzer(unittest.TestCase):
    def setUp(self):
        '''
        Creates sample data for this test
        '''

        self.data = pd.DataFrame({
            "age": [18, 20, 33, 23],
            "gender": ["Male", "Female", "Female", "Male"],
            "score": [70, 89, 94, 92],
            "passed": [False, True, True, True],
            "department": pd.Categorical([
                "IT", "Biology", "IT", "Chemistry"
            ])
        })

        self.analyzer = DataAnalyzer(self.data)

    def test_is_binary(self):
        column = pd.Series(["Yes", "No", "No", "No"])

        self.assertTrue(self.analyzer.is_binary(column))

    def test_is_not_binary(self):
        column = self.data["age"]

        self.assertFalse(self.analyzer.is_binary(column))

    def test_is_continuous(self):
        column = self.data["score"]

        self.assertTrue(self.analyzer.is_continuous(column))

    def test_is_categorical(self):
        column = self.data["department"]

        self.assertTrue(self.analyzer.is_categorical(column))

    def test_identify_types(self):
        expected = {
            "age": "continuous",
            "gender": "binary",
            "score": "continuous",
            "passed": "binary",
            "department": "categorical"
        }

        self.assertEqual(self.analyzer.identify_types(), expected)

    