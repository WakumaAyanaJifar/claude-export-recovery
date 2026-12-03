from __future__ import annotations

from urllib.parse import urlparse

from claude_export_recovery.manifest.models import ExportManifest, ManifestValidation


def validate_manifest(manifest: ExportManifest) -> ManifestValidation:
    errors: list[str] = []
    warnings: list[str] = list(manifest.warnings)

    if not manifest.data_files:
        warnings.append("No archive entries were found in data_files.")

    seen_names: set[str] = set()
    for index, entry in enumerate(manifest.data_files):
        normalized = entry.filename.casefold()
        if normalized in seen_names:
            errors.append(f"Duplicate archive filename: {entry.filename}")
        seen_names.add(normalized)

        if entry.filename in {".", ".."} or "/" in entry.filename or "\\" in entry.filename:
            errors.append(f"Archive filename must not contain a path: data_files[{index}].")

        if entry.export_url:
            parsed = urlparse(entry.export_url)
            if parsed.scheme != "https" or not parsed.hostname:
                warnings.append(
                    f"data_files[{index}] has a non-HTTPS or malformed download URL."
                )

    return ManifestValidation(errors=tuple(errors), warnings=tuple(warnings))
