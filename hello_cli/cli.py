import argparse
import sys
from typing import List, Optional

from hello_cli.__init__ import __version__
from hello_cli.formatter import TextFormatter, GREETINGS
from hello_cli.utils import configure_logging, get_system_diagnostics

def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hello-cli",
        description="A feature-rich Hello World CLI application built with Python.",
        epilog="Example: hello-cli --name Alice --language spanish --uppercase"
    )

    parser.add_argument(
        "-n", "--name",
        type=str,
        default="World",
        help="Target name to greet (default: World)"
    )

    parser.add_argument(
        "-l", "--language",
        type=str,
        default="english",
        choices=list(GREETINGS.keys()),
        help=f"Language for the greeting (choices: {', '.join(GREETINGS.keys())})"
    )

    parser.add_argument(
        "-u", "--uppercase",
        action="store_true",
        help="Convert the greeting output to uppercase"
    )

    parser.add_argument(
        "-r", "--repeat",
        type=int,
        default=1,
        help="Number of times to repeat the greeting (default: 1)"
    )

    parser.add_argument(
        "-f", "--format",
        dest="output_format",
        choices=["text", "json"],
        default="text",
        help="Output format: text or json (default: text)"
    )

    parser.add_argument(
        "--banner",
        action="store_true",
        help="Display the ASCII art logo before output"
    )

    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable colorized output in terminal"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose output mode"
    )

    parser.add_argument(
        "--info",
        action="store_true",
        help="Display system runtime diagnostics and exit"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}"
    )

    return parser

def main(args: Optional[List[str]] = None) -> int:
    parser = create_parser()
    parsed_args = parser.parse_args(args)

    configure_logging(parsed_args.verbose)
    formatter = TextFormatter(color_enabled=not parsed_args.no_color)

    if parsed_args.info:
        diagnostics = get_system_diagnostics()
        print(formatter.colorize("--- System Diagnostics ---", "bold"))
        for k, v in diagnostics.items():
            print(f"  {formatter.colorize(k, 'yellow')}: {v}")
        return 0

    if parsed_args.banner and parsed_args.output_format == "text":
        print(formatter.format_banner())

    greeting_output = formatter.format_greeting(
        name=parsed_args.name,
        language=parsed_args.language,
        uppercase=parsed_args.uppercase,
        repeat=parsed_args.repeat,
        output_format=parsed_args.output_format
    )

    print(greeting_output)
    return 0

if __name__ == "__main__":
    sys.exit(main())
