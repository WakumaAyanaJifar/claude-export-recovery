# Architecture

The project is organized into independent layers:

1. `ui`: PySide6 presentation layer.
2. `services`: application workflows and orchestration.
3. `manifest`: manifest parsing and validation.
4. `downloader`: future user-controlled archive acquisition.
5. `archives`: future ZIP inspection and safe extraction.
6. `parsers`: future export-format adapters and normalization.
7. `database`: future local SQLite persistence and search.
8. `security`: validation and safety utilities.

Long-running tasks should execute outside the GUI thread. The GUI should communicate with workers through Qt signals and slots.

The v0.1 release intentionally performs no network requests.
