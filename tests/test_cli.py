import unittest
from io import StringIO
import sys
from unittest.mock import patch
from hello_cli.cli import main

class TestCLI(unittest.TestCase):
    @patch("sys.stdout", new_callable=StringIO)
    def test_cli_default(self, mock_stdout):
        exit_code = main([])
        self.assertEqual(exit_code, 0)
        self.assertIn("Hello, World!", mock_stdout.getvalue())

    @patch("sys.stdout", new_callable=StringIO)
    def test_cli_custom_name(self, mock_stdout):
        exit_code = main(["--name", "Developer"])
        self.assertEqual(exit_code, 0)
        self.assertIn("Hello, Developer!", mock_stdout.getvalue())

    @patch("sys.stdout", new_callable=StringIO)
    def test_cli_json_format(self, mock_stdout):
        exit_code = main(["--name", "Alice", "-f", "json"])
        self.assertEqual(exit_code, 0)
        self.assertIn('"target": "Alice"', mock_stdout.getvalue())

    @patch("sys.stdout", new_callable=StringIO)
    def test_cli_info_flag(self, mock_stdout):
        exit_code = main(["--info"])
        self.assertEqual(exit_code, 0)
        self.assertIn("System Diagnostics", mock_stdout.getvalue())

if __name__ == "__main__":
    unittest.main()
