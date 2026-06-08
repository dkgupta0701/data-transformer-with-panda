import unittest
import pandas as pd


class TestTransformerProcessInput(unittest.TestCase):
    def test_single_entry_brain_rowe(self):
        result = self.execute_sut()
        self.assertDictEqual(
            result["Brian Rowe"],
            {
                "points": 299,
                "number": 3,
                "No1": 1,
                "No2": 1,
                "No3": 2,
            },
        )

    def test_single_entry_celina_lamb(self):
        result = self.execute_sut()
        self.assertDictEqual(
            result["Celia Lamb"],
            {"points": 192, "number": 2, "No1": 5, "No3": 5},
        )

    def test_entry_numbers(self):
        result = self.execute_sut()
        self.assertEqual(len(result), 275)

    def setUp(self):
        from app.transformer import Transformer

        self._transformer = Transformer("tests/data/input.xlsx")
        self._excel_parse = lambda obj: pd.ExcelFile(obj.input_path).parse(None)
        self._sut = self._transformer._process_input

    def execute_sut(self):
        return self._sut()
