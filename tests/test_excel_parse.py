import datetime
import unittest


class TestTransformerToHTML(unittest.TestCase):
    def test_result_dict_type(self):
        result = self.execute_sut()

        self.assertIsInstance(result, dict)

    def test_result_keys(self):
        result = self.execute_sut()

        self.assertEqual(list(result.keys()), ["No1", "No2", "No3"])

    def test_result_values(self):
        result = self.execute_sut()
        sheet1, sheet2, sheet3 = result.values()

        self.assertDictEqual(
            sheet1.take([1]).to_dict(),
            {
                "place": {1: 2},
                "name": {1: "Lynda Klein"},
                "time": {1: datetime.time(0, 18, 34)},
            },
        )
        self.assertDictEqual(
            sheet2.take([1, 5]).to_dict(),
            {
                "place": {1: 2, 5: 6},
                "name": {1: "Yvette Burton", 5: "Rose Holmes"},
                "time": {1: datetime.time(0, 17, 33), 5: datetime.time(0, 17, 57)},
            },
        )

    def setUp(self):
        from app.transformer import Transformer

        self._sut = Transformer("tests/data/input.xlsx")._parse_excel_file

    def execute_sut(self):
        return self._sut()
