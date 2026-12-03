import pytest

from claude_export_recovery.manifest.parser import ManifestError, parse_manifest_text
from claude_export_recovery.manifest.validator import validate_manifest

SAMPLE = '''
{
  "version": "1.0",
  "created_at": "2026-12-03T06:29:21Z",
  "total_files": 2,
  "data_files": [
    {"filename": "conversations-000.zip", "category": "conversations", "part": 0,
     "export_url": "https://claude.ai/example"},
    {"filename": "frames-000.zip", "category": "frames", "part": 0}
  ]
}
'''


def test_parse_manifest_entries():
    manifest = parse_manifest_text(SAMPLE)
    assert manifest.version == "1.0"
    assert len(manifest.data_files) == 2
    assert manifest.data_files[0].category == "conversations"


def test_manifest_count_mismatch_is_warning():
    manifest = parse_manifest_text(
        '{"total_files": 3, "data_files": [{"filename": "one.zip"}]}'
    )
    assert manifest.warnings
    assert "declares 3 files" in manifest.warnings[0]


def test_invalid_json_raises_manifest_error():
    with pytest.raises(ManifestError):
        parse_manifest_text("{not json}")


def test_root_must_be_object():
    with pytest.raises(ManifestError):
        parse_manifest_text("[]")


def test_duplicate_filename_is_invalid():
    manifest = parse_manifest_text(
        '{"data_files": [{"filename": "a.zip"}, {"filename": "A.zip"}]}'
    )
    result = validate_manifest(manifest)
    assert not result.is_valid


def test_https_url_is_accepted_without_network_access():
    manifest = parse_manifest_text(SAMPLE)
    result = validate_manifest(manifest)
    assert result.is_valid
