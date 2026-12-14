# Proposal

## Why

Papers selected in Zotero already have bibliographic metadata and attached PDFs. The current wiki checklist requires a source URL, so filing those papers means copying citations and pairing files by hand.

## What Changes

- Add an explicit, read-only import from Zotero Desktop that defaults to the `AI Wiki` collection and previews what will be queued.
- Queue eligible papers with their attached PDFs and citation metadata, then process them through the existing inbox workflow, even after Zotero closes.
- Carry a supplied DOI into Paper frontmatter in bare form and use it to detect duplicate publication versions. Use Zotero item identity and existing source evidence for papers without a DOI.
- Report missing or ambiguous PDFs per item, and make repeated imports safe for existing queue entries and wiki pages.

## Capabilities

### New Capabilities

### Modified Capabilities

- `paper-ingestion` supports importing, capturing, and reconciling Zotero-backed inbox entries.

## Impact

The change affects the `ai_wiki` CLI, inbox and capture handling, and the Paper schema and ingestion guide. Import uses Zotero Desktop's local API and local attachment files. The initial scope is the desktop personal library and explicitly invoked collection imports.
