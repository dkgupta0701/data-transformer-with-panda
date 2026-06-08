import unittest
from unittest import mock


class TestTransformerToHTML(unittest.TestCase):
    def test_private_methods_called(self):
        results_fake = {}
        html_fake = ""
        self._sut._process_input = mock.Mock(return_value=results_fake)
        self._sut._generate_html = mock.Mock(return_value=html_fake)
        self._sut._save_output_file = mock.Mock()

        self.execute_sut()

        self._sut._process_input.assert_called_once_with()
        self._sut._generate_html.assert_called_once_with(results_fake)
        self._sut._save_output_file.assert_called_once_with(html_fake)

    def setUp(self):
        from app.transformer import Transformer

        self._sut = Transformer("tests/data/input.xlsx")

    def execute_sut(self):
        from app.transformer import HTML

        return self._sut.generate(HTML)
