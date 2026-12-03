# Troubleshooting

## The manifest opens as a JSON file instead of downloading conversations

A manifest is an index describing the export's archive files. It is not itself the conversation archive. In this release, import the manifest to inspect the archive entries; archive downloading is planned.

## Invalid JSON

Make sure the selected file is the original manifest JSON and was downloaded completely.

## Missing archive entries

The manifest may be incomplete or may use a newer structure. Preserve the original file and report the issue using a synthetic example. Never publish signed export URLs.
