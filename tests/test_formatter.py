import unittest
import json
from hello_cli.formatter import TextFormatter

class TestTextFormatter(unittest.TestCase):
    def setUp(self):
        self.formatter = TextFormatter(color_enabled=False)

    def test_default_greeting(self):
        result = self.formatter.format_greeting()
        self.assertEqual(result, "Hello, World!")

    def test_custom_name_and_language(self):
        result = self.formatter.format_greeting(name="Alice", language="spanish")
        self.assertEqual(result, "Hola, Alice!")

    def test_uppercase_flag(self):
        result = self.formatter.format_greeting(name="Bob", uppercase=True)
        self.assertEqual(result, "HELLO, BOB!")

    def test_repeat_option(self):
        result = self.formatter.format_greeting(name="World", repeat=2)
        lines = result.splitlines()
        self.assertEqual(len(lines), 2)
        self.assertIn("Hello, World!", lines[0])

    def test_json_formatting(self):
        result = self.formatter.format_greeting(name="Charlie", language="french", output_format="json")
        data = json.loads(result)
        self.assertEqual(data["target"], "Charlie")
        self.assertEqual(data["salutation"], "Bonjour")
        self.assertEqual(data["message"], "Bonjour, Charlie!")

if __name__ == "__main__":
    unittest.main()
