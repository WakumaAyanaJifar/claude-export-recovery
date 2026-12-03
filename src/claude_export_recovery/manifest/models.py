from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ArchiveEntry:
    filename: str
    category: str | None = None
    part: int | None = None
    batch_index: int | None = None
    export_url: str | None = field(default=None, repr=False)


@dataclass(frozen=True)
class ExportManifest:
    version: str | None
    created_at: str | None
    total_files: int | None
    data_files: tuple[ArchiveEntry, ...]
    warnings: tuple[str, ...] = ()


@dataclass(frozen=True)
class ManifestValidation:
    errors: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()

    @property
    def is_valid(self) -> bool:
        return not self.errors
