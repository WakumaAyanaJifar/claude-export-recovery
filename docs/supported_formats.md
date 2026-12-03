# Supported Formats

## Claude account export manifest

The initial parser supports a JSON object with a `data_files` array. Each entry is expected to include a non-empty `filename`; optional fields include `category`, `part`, `batch_index`, and `export_url`.

The format may change. Unknown fields are ignored, and the application should preserve original source files.

Conversation archive parsing is not implemented in v0.1.
