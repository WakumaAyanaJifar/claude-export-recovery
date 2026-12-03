# Claude Export Recovery

A privacy-first, cross-platform desktop application for importing, validating, and organizing Claude.ai account data exports.

> Independent community project. Not affiliated with, endorsed by, or supported by Anthropic.

## Current status

**v0.1 foundation scaffold.** This release includes the desktop application shell, manifest import and validation, a basic dashboard, tests, and GitHub Actions. It does **not** yet download export archives or reconstruct conversations.

## Features in this release

- Import a Claude export manifest (`.json`).
- Validate the manifest structure and archive entries.
- Display discovered archive parts, categories, and filenames.
- Run locally on Windows, macOS, and Linux.
- Keep manifest contents on the user's computer.

## Requirements

- Python 3.11 or newer
- `uv` (recommended) or `pip`

## Run from source

```bash
uv sync --extra dev
uv run claude-export-recovery
```

Alternatively:

```bash
python -m venv .venv
# Activate the virtual environment, then:
pip install -e ".[dev]"
claude-export-recovery
```

## Run tests

```bash
uv run pytest
```

## Importing an export

1. Open Claude Export Recovery.
2. Select **Import manifest**.
3. Choose the manifest JSON file supplied by Claude.
4. Review the discovered archive entries and validation messages.

The application currently reads manifest metadata only. Downloading archives, ZIP extraction, conversation reconstruction, and offline search are planned for later releases.

## Privacy and security

- Manifest parsing is performed locally.
- The application does not request Claude passwords, browser cookies, or session tokens.
- Do not share a manifest publicly: export URLs may contain temporary access capabilities.
- Do not upload real manifests, signed URLs, conversation archives, or private conversation contents to public issue trackers.
- This initial version does not make network requests.

## Roadmap

- [x] PySide6 desktop application shell
- [x] Manifest parser and structural validation
- [x] Basic manifest import screen
- [x] Unit tests and CI workflow
- [ ] Download workflow with explicit user-controlled browser handoff
- [ ] Archive integrity checks and safe extraction
- [ ] Conversation format detection and parsing
- [ ] SQLite indexing and offline search
- [ ] Markdown, JSON, and HTML export
- [ ] Packaged builds for Windows, macOS, and Linux

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) first. Use synthetic or anonymized fixtures only.

## License

MIT. See [LICENSE](LICENSE).
