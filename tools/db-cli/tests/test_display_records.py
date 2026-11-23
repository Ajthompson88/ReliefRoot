import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from decimal import Decimal

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import display_records


class TestDisplayRecords(unittest.TestCase):

    def test_redacts_authentication_sessions(self):
        records = [
            ("example-session-id", {"userId": "123"}, "2026-09-11")
        ]
        column_names = ["sid", "sess", "expire"]

        output = io.StringIO()

        with redirect_stdout(output):
            display_records(records, column_names, "session")

        result = output.getvalue()

        self.assertIn("sid: [REDACTED]", result)
        self.assertIn("sess: [REDACTED]", result)
        self.assertNotIn("example-session-id", result)
        self.assertNotIn("123", result)


    def test_displays_normal_records(self):
        records = [
            ("123", "Pain", "PHYSICAL")
        ]
        column_names = ["id", "name", "category"]

        output = io.StringIO()

        with redirect_stdout(output):
            display_records(records, column_names, "Metric")

        result = output.getvalue()

        self.assertIn("id: 123", result)
        self.assertIn("name: Pain", result)
        self.assertIn("category: PHYSICAL", result)


    def test_formats_decimal_values(self):
        records = [
            ("Test Product", Decimal("12.345"))
        ]
        column_names = ["name", "price"]

        output = io.StringIO()

        with redirect_stdout(output):
            display_records(records, column_names, "Product")

        result = output.getvalue()

        self.assertIn("price: 12.34", result)
        self.assertNotIn("12.345", result)


if __name__ == "__main__":
    unittest.main()
