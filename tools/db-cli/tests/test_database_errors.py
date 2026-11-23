import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import psycopg

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import main


class TestDatabaseErrors(unittest.TestCase):

    @patch("builtins.input", side_effect=["4", "5"])
    @patch("main.connect_to_database")
    def test_database_connection_failure(self, mock_connection, mock_input):
        mock_connection.side_effect = psycopg.OperationalError(
            "Simulated database connection failure"
        )

        output = io.StringIO()

        with redirect_stdout(output):
            main()

        result = output.getvalue()

        self.assertIn("Unable to connect to PostgreSQL", result)
        self.assertIn("Returning to main menu", result)
        mock_connection.assert_called_once()


if __name__ == "__main__":
    unittest.main()
