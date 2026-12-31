import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import view_records, search_records


class TestInputValidation(unittest.TestCase):

    @patch("main.connect_to_database")
    @patch("builtins.input", return_value="")
    def test_view_records_rejects_empty_selection(self, mock_input, mock_connection):
        output = io.StringIO()

        with redirect_stdout(output):
            view_records()

        result = output.getvalue()

        self.assertIn("ERROR: Invalid table number.", result)
        mock_connection.assert_called_once()


    @patch("main.connect_to_database")
    @patch("builtins.input", return_value="-1")
    def test_view_records_rejects_negative_selection(self, mock_input, mock_connection):
        output = io.StringIO()

        with redirect_stdout(output):
            view_records()

        result = output.getvalue()

        self.assertIn("ERROR: Invalid table number.", result)
        mock_connection.assert_called_once()


    @patch("main.connect_to_database")
    @patch("builtins.input", return_value="abc")
    def test_view_records_rejects_nonnumeric_selection(self, mock_input, mock_connection):
        output = io.StringIO()

        with redirect_stdout(output):
            view_records()

        result = output.getvalue()

        self.assertIn("ERROR: Invalid table number.", result)
        mock_connection.assert_called_once()


    @patch("main.connect_to_database")
    @patch("builtins.input", return_value="4")
    def test_view_records_rejects_out_of_range_selection(self, mock_input, mock_connection):
        output = io.StringIO()

        with redirect_stdout(output):
            view_records()

        result = output.getvalue()

        self.assertIn("ERROR: Invalid table number.", result)
        mock_connection.assert_called_once()


    @patch("main.connect_to_database")
    @patch("builtins.input", return_value="²")
    def test_view_records_rejects_unicode_selection(self, mock_input, mock_connection):
        output = io.StringIO()

        with redirect_stdout(output):
            view_records()

        result = output.getvalue()

        self.assertIn("ERROR: Invalid table number.", result)
        mock_connection.assert_called_once()


    @patch("main.connect_to_database")
    @patch("builtins.input", return_value="1.5")
    def test_view_records_rejects_decimal_selection(self, mock_input, mock_connection):
        output = io.StringIO()

        with redirect_stdout(output):
            view_records()

        result = output.getvalue()

        self.assertIn("ERROR: Invalid table number.", result)
        mock_connection.assert_called_once()

    @patch("main.connect_to_database")
    @patch("builtins.input", return_value="0")
    def test_view_records_rejects_zero_selection(self, mock_input, mock_connection):
        mock_db = mock_connection.return_value.__enter__.return_value
        mock_cursor = mock_db.cursor.return_value.__enter__.return_value

        mock_cursor.fetchall.return_value = [
            ("Cultivar",),
            ("Metric",),
            ("Effect",),
        ]

        output = io.StringIO()

        with redirect_stdout(output):
            view_records()

        result = output.getvalue()

        self.assertIn("ERROR: Invalid table number.", result)
        mock_connection.assert_called_once()



    @patch("main.connect_to_database")
    @patch("builtins.input", return_value="")
    def test_search_records_rejects_empty_table(self, mock_input, mock_connection):
        output = io.StringIO()

        with redirect_stdout(output):
            search_records()

        result = output.getvalue()

        self.assertIn("ERROR: Table name cannot be empty.", result)
        mock_connection.assert_not_called()


    @patch("main.connect_to_database")
    @patch("builtins.input", side_effect=["Metric", ""])
    def test_search_records_rejects_empty_column(self, mock_input, mock_connection):
        mock_cursor = MagicMock()
        mock_cursor.fetchone.return_value = ("Metric",)

        mock_connection.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value = mock_cursor

        output = io.StringIO()

        with redirect_stdout(output):
            search_records()

        result = output.getvalue()

        self.assertIn("ERROR: Column name cannot be empty.", result)
        self.assertEqual(mock_cursor.execute.call_count, 1)


    @patch("main.connect_to_database")
    @patch("builtins.input", side_effect=["Metric", "name", ""])
    def test_search_records_rejects_empty_search(self, mock_input, mock_connection):
        mock_cursor = MagicMock()

        mock_cursor.fetchone.side_effect = [
            ("Metric",),
            ("name", "text")
        ]

        mock_connection.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value = mock_cursor

        output = io.StringIO()

        with redirect_stdout(output):
            search_records()

        result = output.getvalue()

        self.assertIn("ERROR: Search value cannot be empty.", result)
        self.assertEqual(mock_cursor.execute.call_count, 2)


if __name__ == "__main__":
    unittest.main()
