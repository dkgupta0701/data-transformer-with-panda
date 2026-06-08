import unittest

import pandas as pd
import numpy as np


class TestTransformerProcessInput(unittest.TestCase):
    def test_class_table(self):
        html_str = self.execute_sut(
            {"Harry Bowman": {"points": 100, "number": 1, "No1": 1}}
        )

        self.assertRegex(html_str, r'class=.*table.*"')

    def test_id(self):
        html_str = self.execute_sut(
            {"Harry Bowman": {"points": 100, "number": 1, "No1": 1}}
        )
        self.assertIn('id="sport-result"', html_str)

    def test_border(self):
        html_str = self.execute_sut(
            {"Harry Bowman": {"points": 100, "number": 1, "No1": 1}}
        )
        self.assertIn('border="2"', html_str)

    def test_name_and_surname_column_name(self):
        html_str = self.execute_sut(
            {"Harry Bowman": {"points": 100, "number": 1, "No1": 1}}
        )
        self.assertIn("<th>name and surname</th>", html_str)

    def test_sheet_name_as_column(self):
        data = {
            "Kerry Diaz": {"points": 300, "number": 3, "No1": 1, "No2": 1, "No3": 1},
            "Dora Miller": {"points": 197, "number": 2, "No1": 2, "No3": 3},
            "Daniel Simon": {"points": 197, "number": 2, "No1": 3, "No3": 2},
            "Harry Bowman": {"points": 97, "number": 1, "No3": 4},
        }
        html_str = self.execute_sut(data)
        self.assertIn("<th>No1</th>", html_str)
        self.assertIn("<th>No2</th>", html_str)
        self.assertIn("<th>No3</th>", html_str)

    def test_generated_table_data(self):
        data = {
            "Kerry Diaz": {"points": 300, "number": 3, "No1": 1, "No2": 1, "No3": 1},
            "Dora Miller": {"points": 197, "number": 2, "No1": 2, "No3": 3},
            "Daniel Simon": {"points": 197, "number": 2, "No1": 3, "No3": 2},
            "Harry Bowman": {"points": 97, "number": 1, "No3": 4},
        }
        html_str = self.execute_sut(data)
        loaded_data = pd.read_html(html_str)
        df = loaded_data[0]
        df = df.fillna(np.nan).replace([[np.nan]], [None])
        self.assertDictEqual(
            df.to_dict(orient="split"),
            {
                "index": [0, 1, 2, 3],
                "columns": [
                    "Unnamed: 0",
                    "name and surname",
                    "No1",
                    "No2",
                    "No3",
                    "number",
                    "points",
                ],
                "data": [
                    [1, "Kerry Diaz", 1.0, 1.0, 1, 3, 300],
                    [2, "Dora Miller", 2.0, None, 3, 2, 197],
                    [3, "Daniel Simon", 3.0, None, 2, 2, 197],
                    [4, "Harry Bowman", None, None, 4, 1, 97],
                ],
            },
        )

    def test_full_html(self):
        data = {
            "Kerry Diaz": {"points": 300, "number": 3, "No1": 1, "No2": 1, "No3": 1},
            "Dora Miller": {"points": 197, "number": 2, "No1": 2, "No3": 3},
            "Daniel Simon": {"points": 197, "number": 2, "No1": 3, "No3": 2},
            "Harry Bowman": {"points": 97, "number": 1, "No3": 4},
        }
        self.maxDiff = None
        html_str = self.execute_sut(data)
        self.assertEqual(
            html_str,
            """<table border="2" class="dataframe results table" id="sport-result">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>name and surname</th>
      <th>No1</th>
      <th>No2</th>
      <th>No3</th>
      <th>number</th>
      <th>points</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>1</th>
      <td>Kerry Diaz</td>
      <td>1</td>
      <td>1</td>
      <td>1</td>
      <td>3</td>
      <td>300</td>
    </tr>
    <tr>
      <th>2</th>
      <td>Dora Miller</td>
      <td>2</td>
      <td></td>
      <td>3</td>
      <td>2</td>
      <td>197</td>
    </tr>
    <tr>
      <th>3</th>
      <td>Daniel Simon</td>
      <td>3</td>
      <td></td>
      <td>2</td>
      <td>2</td>
      <td>197</td>
    </tr>
    <tr>
      <th>4</th>
      <td>Harry Bowman</td>
      <td></td>
      <td></td>
      <td>4</td>
      <td>1</td>
      <td>97</td>
    </tr>
  </tbody>
</table>""",
        )

    def setUp(self):
        from app.transformer import Transformer

        self._transformer = Transformer("tests/data/input.xlsx")
        self._excel_parse = lambda obj: pd.ExcelFile(obj.input_path).parse(None)
        self._sut = self._transformer._generate_html

    def execute_sut(self, data):
        return self._sut(data)
