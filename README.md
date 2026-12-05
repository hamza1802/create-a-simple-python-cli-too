# Hello CLI

![Python](https://img.shields.io/badge/Python-3.8%2B-111111?style=flat-square&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Runtime%20Deps-Zero-111111?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-111111?style=flat-square)

A lightweight, zero-dependency Python CLI for personalized multilingual greetings, ASCII art banners, ANSI colorized output, structured JSON output, and system environment diagnostics.

---

## Features

- **Multi-Language Support**: English, Spanish, French, German, Italian, Japanese, and Chinese.
- **Structured JSON & Text Output**: Plain terminal text or machine-readable JSON for shell piping.
- **ASCII Banner Art & ANSI Colors**: Stylized banner rendering with `--no-color` toggle.
- **System Diagnostics**: Built-in `--info` environment inspector.
- **Zero External Dependencies**: Standard library only (`argparse`, `json`, `platform`, `unittest`).

---

## Quick Start

```bash
pip install -e .
# or run directly:
python -m hello_cli
```

Examples:

```bash
python -m hello_cli --name Developer --language spanish
python -m hello_cli --banner --name Alice --uppercase
python -m hello_cli --name Bob -f json
python -m hello_cli --info
```

---

## CLI Options

| Flag | Long Flag | Description | Default |
| --- | --- | --- | --- |
| `-n` | `--name` | Target name to greet | `World` |
| `-l` | `--language` | Greeting language | `english` |
| `-u` | `--uppercase` | Convert greeting to uppercase | `False` |
| `-r` | `--repeat` | Repeat count | `1` |
| `-f` | `--format` | Output format (`text` or `json`) | `text` |
| | `--banner` | Display ASCII art banner | `False` |
| | `--no-color` | Disable ANSI colors | `False` |
| `-v` | `--verbose` | Enable debug logging | `False` |
| | `--info` | Show system diagnostics | `False` |

---

## Testing

```bash
python -m unittest discover tests
```
