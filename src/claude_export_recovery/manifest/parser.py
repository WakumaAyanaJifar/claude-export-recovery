from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from claude_export_recovery.manifest.models import ArchiveEntry, ExportManifest


class ManifestError(ValueError):
    """Raised when a manifest cannot be read or parsed."""


def parse_manifest_file(path: str | Path) -> ExportManifest:
    manifest_path = Path(path)
    try:
        raw_text = manifest_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise ManifestError(f"Could not read manifest: {exc}") from exc
    return parse_manifest_text(raw_text)


def parse_manifest_text(raw_text: str) -> ExportManifest:
    try:
        payload: Any = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ManifestError(f"Invalid JSON at line {exc.lineno}, column {exc.colno}.") from exc

    if not isinstance(payload, dict):
        raise ManifestError("The manifest root must be a JSON object.")

    raw_files = payload.get("data_files", [])
    if not isinstance(raw_files, list):
        raise ManifestError("'data_files' must be a JSON array.")

    entries: list[ArchiveEntry] = []
    for index, item in enumerate(raw_files):
        if not isinstance(item, dict):
            raise ManifestError(f"data_files[{index}] must be a JSON object.")
        filename = item.get("filename")
        if not isinstance(filename, str) or not filename.strip():
            raise ManifestError(f"data_files[{index}] is missing a valid filename.")

        entries.append(
            ArchiveEntry(
                filename=filename.strip(),
                category=_optional_string(item.get("category")),
                part=_optional_int(item.get("part")),
                batch_index=_optional_int(item.get("batch_index")),
                export_url=_optional_string(item.get("export_url")),
            )
        )

    version = _optional_string(payload.get("version"))
    created_at = _optional_string(payload.get("created_at"))
    total_files = _optional_int(payload.get("total_files"))

    warnings: list[str] = []
    if total_files is not None and total_files != len(entries):
        warnings.append(
            f"Manifest declares {total_files} files, but contains {len(entries)} data_files entries."
        )

    return ExportManifest(
        version=version,
        created_at=created_at,
        total_files=total_files,
        data_files=tuple(entries),
        warnings=tuple(warnings),
    )


def _optional_string(value: Any) -> str | None:
    return value.strip() if isinstance(value, str) and value.strip() else None


def _optional_int(value: Any) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) else None
