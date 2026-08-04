import json
import sys
from typing import Dict, Any, Optional

# ANSI Color codes for formatted terminal output
COLORS = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "green": "\033[32m",
    "cyan": "\033[36m",
    "yellow": "\033[33m",
    "magenta": "\033[35m",
    "blue": "\033[34m",
    "red": "\033[31m",
}

GREETINGS = {
    "english": "Hello",
    "spanish": "Hola",
    "french": "Bonjour",
    "german": "Hallo",
    "italian": "Ciao",
    "japanese": "Konnichiwa",
    "chinese": "Ni Hao",
}

ASCII_BANNER = r"""
  _  _      _ _         ____ _     ___ 
 | || | ___| | | ___   / ___| |   |_ _|
 | || |/ _ \ | |/ _ \ | |   | |    | | 
 | __ |  __/ | | (_) || |___| |___ | | 
 |_||_|\___|_|_|\___/  \____|_____|___|
                                       
"""

class TextFormatter:
    def __init__(self, color_enabled: bool = True):
        self.color_enabled = color_enabled and sys.stdout.isatty()

    def colorize(self, text: str, color_name: str) -> str:
        if not self.color_enabled or color_name not in COLORS:
            return text
        return f"{COLORS[color_name]}{text}{COLORS['reset']}"

    def format_banner(self) -> str:
        return self.colorize(ASCII_BANNER, "cyan")

    def format_greeting(
        self,
        name: str = "World",
        language: str = "english",
        uppercase: bool = False,
        repeat: int = 1,
        output_format: str = "text"
    ) -> str:
        lang_key = language.lower()
        salutation = GREETINGS.get(lang_key, GREETINGS["english"])
        
        greeting_text = f"{salutation}, {name}!"
        if uppercase:
            greeting_text = greeting_text.upper()

        if output_format.lower() == "json":
            payload = {
                "message": greeting_text,
                "salutation": salutation,
                "target": name,
                "language": lang_key,
                "repeat_count": repeat
            }
            return json.dumps(payload, indent=2)

        lines = []
        for i in range(max(1, repeat)):
            prefix = self.colorize(f"[{i+1}/{repeat}] ", "dim") if repeat > 1 else ""
            colored_greeting = self.colorize(greeting_text, "green")
            lines.append(f"{prefix}{colored_greeting}")

        return "\n".join(lines)
