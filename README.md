# Hello CLI

A fast, customizable, and modern Python Command Line Interface (CLI) application for printing personalized greetings, banners, and structured JSON output.

## Features

- 🌍 **Multi-Language Support**: English, Spanish, French, German, Italian, Japanese, and Chinese.
- 🎨 **Colorized Output**: ANSI styled text formatting for terminal environments.
- 🎨 **ASCII Banner Art**: Render stylized logo banners.
- 📄 **Structured JSON Output**: Ideal for programmatic integration and shell piping.
- 🔄 **Repeat Greetings**: Print greetings multiple times with index prefixes.
- ℹ️ **System Diagnostics**: Built-in system environment inspector.
- ⚡ **Zero External Dependencies**: Powered purely by standard Python libraries.

## Installation

### Local Installation

Clone the repository and install using `pip`:

```bash
pip install -e .
```

Alternatively, run directly with Python:

```bash
python -m hello_cli
```

## Usage Instructions

### Basic Greeting

```bash
python -m hello_cli
# Output: Hello, World!
```

### Custom Name and Language

```bash
python -m hello_cli --name Developer --language spanish
# Output: Hola, Developer!
```

### ASCII Banner with Uppercase Greeting

```bash
python -m hello_cli --banner --name Alice --uppercase
```

### JSON Output

```bash
python -m hello_cli --name Bob -f json
```

### System Info

```bash
python -m hello_cli --info
```

## Options Summary

| Flag | Long Flag | Description | Default |
| --- | --- | --- | --- |
| `-n` | `--name` | Target name to greet | `World` |
| `-l` | `--language` | Greeting language choice | `english` |
| `-u` | `--uppercase` | Convert greeting to uppercase | `False` |
| `-r` | `--repeat` | Number of times to repeat | `1` |
| `-f` | `--format` | Output format (`text` or `json`) | `text` |
| | `--banner` | Display ASCII art logo | `False` |
| | `--no-color` | Disable ANSI color codes | `False` |
| `-v` | `--verbose` | Enable debug logging | `False` |
| | `--info` | Show system diagnostics | `False` |

## Running Tests

Run the built-in test suite using standard Python `unittest`:

```bash
python -m unittest discover tests
```

## License

MIT License
