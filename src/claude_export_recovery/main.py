from __future__ import annotations

import sys

from PySide6.QtWidgets import QApplication

from claude_export_recovery.ui.main_window import MainWindow


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Claude Export Recovery")
    app.setOrganizationName("Claude Export Recovery")
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
