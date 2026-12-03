from __future__ import annotations

from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QWidget


class DashboardPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 28)
        title = QLabel("Dashboard")
        title.setStyleSheet("font-size:28px; font-weight:650;")
        subtitle = QLabel(
            "Import a Claude export manifest to inspect the archive parts available to you."
        )
        subtitle.setStyleSheet("font-size:14px; color:#667789;")
        self.summary = QLabel("No manifest imported yet")
        self.summary.setWordWrap(True)
        self.summary.setStyleSheet("font-size:16px; padding:18px;")
        card = QFrame()
        card.setStyleSheet("QFrame { background:white; border:1px solid #E0E6ED; border-radius:10px; }")
        card_layout = QVBoxLayout(card)
        card_layout.addWidget(self.summary)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(18)
        layout.addWidget(card)
        layout.addStretch()

    def set_manifest_summary(self, filename: str, count: int) -> None:
        self.summary.setText(
            f"Imported: {filename}\nArchive entries discovered: {count}\n"
            "The current release inspects manifest metadata only."
        )
