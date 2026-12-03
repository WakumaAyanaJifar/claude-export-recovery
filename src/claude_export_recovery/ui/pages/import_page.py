from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from claude_export_recovery.manifest.parser import ManifestError, parse_manifest_file
from claude_export_recovery.manifest.validator import validate_manifest


class ImportPage(QWidget):
    manifest_loaded = Signal(str, int)

    def __init__(self) -> None:
        super().__init__()
        self._manifest_path: Path | None = None
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 28)

        title = QLabel("Import Claude export manifest")
        title.setStyleSheet("font-size:26px; font-weight:650;")
        description = QLabel(
            "Select the manifest JSON file provided with your Claude account data export. "
            "The file is read locally and is not uploaded."
        )
        description.setWordWrap(True)
        description.setStyleSheet("color:#667789; font-size:14px;")

        controls = QHBoxLayout()
        self.choose_button = QPushButton("Choose manifest JSON")
        self.choose_button.clicked.connect(self.choose_manifest)
        self.file_label = QLabel("No file selected")
        self.file_label.setStyleSheet("color:#667789;")
        controls.addWidget(self.choose_button)
        controls.addWidget(self.file_label, 1)

        self.status = QLabel("Waiting for a manifest.")
        self.status.setWordWrap(True)
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["Filename", "Category", "Part"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setAlternatingRowColors(True)

        card = QFrame()
        card.setStyleSheet("QFrame { background:white; border:1px solid #E0E6ED; border-radius:10px; }")
        card_layout = QVBoxLayout(card)
        card_layout.addLayout(controls)
        card_layout.addWidget(self.status)
        card_layout.addWidget(self.table)

        layout.addWidget(title)
        layout.addWidget(description)
        layout.addSpacing(16)
        layout.addWidget(card, 1)

    def choose_manifest(self) -> None:
        filename, _ = QFileDialog.getOpenFileName(
            self, "Select Claude export manifest", "", "JSON files (*.json);;All files (*)"
        )
        if not filename:
            return

        try:
            manifest = parse_manifest_file(filename)
            validation = validate_manifest(manifest)
        except ManifestError as exc:
            QMessageBox.critical(self, "Manifest could not be read", str(exc))
            return

        self._manifest_path = Path(filename)
        self.file_label.setText(self._manifest_path.name)
        self.table.setRowCount(len(manifest.data_files))

        for row, entry in enumerate(manifest.data_files):
            values = [entry.filename, entry.category or "Unknown",
                      str(entry.part) if entry.part is not None else "—"]
            for column, value in enumerate(values):
                self.table.setItem(row, column, QTableWidgetItem(value))

        if validation.errors:
            self.status.setText("Validation errors:\n" + "\n".join(validation.errors))
        else:
            message = f"Manifest parsed successfully. Found {len(manifest.data_files)} archive entries."
            if validation.warnings:
                message += "\nWarnings: " + " | ".join(validation.warnings)
            self.status.setText(message)

        self.manifest_loaded.emit(self._manifest_path.name, len(manifest.data_files))
