# Contributing

Thanks for considering a contribution.

## Before opening an issue or pull request

- Search existing issues first.
- Never attach a real Claude export manifest, signed download URL, ZIP archive, or conversation content.
- Use synthetic fixtures or carefully anonymized examples.
- Describe the operating system, Python version, and reproducible steps.

## Development setup

```bash
uv sync --extra dev
uv run pytest
```

## Code guidelines

- Keep parsing and validation logic independent of the GUI.
- Prefer small, typed functions with clear error messages.
- Do not log secrets, signed URLs, or conversation content.
- Add tests for new parsing and validation behavior.
- Keep network access opt-in and user-visible.

## Pull requests

Include a concise summary, tests performed, and screenshots for visible UI changes.
