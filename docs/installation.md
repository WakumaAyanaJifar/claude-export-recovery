# Installation

## From source

Install Python 3.11+ and uv, then run:

```bash
uv sync --extra dev
uv run claude-export-recovery
```

## pip alternative

```bash
python -m venv .venv
pip install -e ".[dev]"
claude-export-recovery
```

## Platform notes

Build and test separately on each target operating system. PyInstaller does not provide general cross-platform binary compilation.
