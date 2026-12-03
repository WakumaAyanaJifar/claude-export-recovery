from __future__ import annotations

from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QListWidget,
    QMainWindow,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from claude_export_recovery.ui.pages.dashboard import DashboardPage
from claude_export_recovery.ui.pages.import_page import ImportPage


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Claude Export Recovery")
        self.resize(1120, 720)
        self.setMinimumSize(850, 560)

        central = QWidget()
        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        self.sidebar = QListWidget()
        self.sidebar.setFixedWidth(220)
        self.sidebar.addItems(
            ["Dashboard", "Import manifest", "Downloads", "Archives",
             "Conversations", "Export & Convert", "Diagnostics", "Settings"]
        )
        self.sidebar.setCurrentRow(0)
        self.sidebar.setStyleSheet(
            "QListWidget { background:#172B42; color:#EAF0F6; border:0; "
            "padding:14px 8px; font-size:14px; }"
            "QListWidget::item { padding:13px 12px; border-radius:6px; }"
            "QListWidget::item:selected { background:#294764; }"
        )

        self.stack = QStackedWidget()
        self.dashboard = DashboardPage()
        self.import_page = ImportPage()
        self.stack.addWidget(self.dashboard)
        self.stack.addWidget(self.import_page)

        for title in ["Downloads", "Archives", "Conversations",
                      "Export & Convert", "Diagnostics", "Settings"]:
            self.stack.addWidget(self._placeholder(title))

        self.sidebar.currentRowChanged.connect(self.stack.setCurrentIndex)
        self.import_page.manifest_loaded.connect(self.dashboard.set_manifest_summary)

        root.addWidget(self.sidebar)
        root.addWidget(self.stack, 1)
        self.setCentralWidget(central)
        self.setStyleSheet(
            "QMainWindow { background:#F4F6F9; }"
            "QLabel { color:#1C2D3F; }"
            "QPushButton { background:#244B70; color:white; border:0; "
            "padding:9px 15px; border-radius:6px; }"
            "QPushButton:hover { background:#315F89; }"
        )

    @staticmethod
    def _placeholder(title: str) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        heading = QLabel(title)
        heading.setStyleSheet("font-size:24px; font-weight:600;")
        note = QLabel("This module is planned for a future release.")
        note.setStyleSheet("color:#68788A; font-size:14px;")
        layout.addWidget(heading)
        layout.addWidget(note)
        layout.addStretch()
        return page
