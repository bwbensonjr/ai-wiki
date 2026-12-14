# Design

## Context

The inbox currently expects a trailing HTTP(S) URL. The capture helper uses that URL as its identity and looks for a local PDF with a matching basename. Publishing journals the source and wiki updates and then completes the checklist line. Paper frontmatter already has an optional `doi` field and candidate lookup already checks it.

## Goals / Non-Goals

- Keep the checklist as the entry point for authoring and publishing. Make the files needed for a Zotero job available after import without a desktop app or network connection.
- Limit this integration to importing selected items from a local personal library. Cloud sync, group libraries, recursive subcollection import, scholarly search, and DOI-only queuing are outside this change.

## Decisions

1. **Read Zotero Desktop through its loopback API.** Add `python -m ai_wiki import-zotero` for preview and `import-zotero --enqueue` to copy files and update the inbox. Use the exact collection name `AI Wiki` by default and allow `--collection-key` for explicit selection. Read the collection's top-level items and each paper's child attachments. Use the attachment file endpoint to obtain its local file path. The local API supports unsynced files and avoids cloud credentials. [Zotero Local API](https://www.zotero.org/support/dev/web_api/v3/local_api), [Zotero API endpoints](https://www.zotero.org/support/dev/web_api/v3/basics)
2. **Persist an imported paper and its PDF as a bundle.** Append a normal checklist line with a machine-readable bundle reference. Store the PDF and a small metadata file together under `inbox/zotero/`, keyed by Zotero library and parent item identity. Retain title, ordered authors, year, venue, DOI and bibliographic URL when supplied, plus collection, parent and attachment identifiers and a PDF checksum. Use the attachment key to distinguish files with identical names. Local API paths are used only to read the attachment and are omitted from persisted metadata. The bundle carries the input across retries on its own.
3. **Commit checklist references only after their bundles are durable.** Stage each complete bundle before moving it to its final location. Under the existing writer lock, re-read queue and wiki state, then append pending lines atomically with the same concurrent-edit protection used for checklist updates. An interrupted import can reuse a complete matching bundle with no checklist reference. A conflicting bundle surfaces for review before reuse. Preview does not create bundles or write queue state. A single eligible PDF per item keeps the choice explicit. Multiple PDFs are reported with enough detail for the user to resolve the selection in Zotero.
4. **Route the bundle through the existing capture and publishing flow.** Verify the retained file against its checksum and pass its local path to `source-ingest`. Carry bibliographic metadata from `next` into staging and enforce the imported DOI during publication when supplied. Keep a stable Zotero source identity and attachment details in the source provenance. Supply `source_url` when an HTTP(S) bibliographic URL is available, including a DOI resolver URL when applicable. Allow Zotero-backed Paper pages without a URL when the exact capture link and Zotero provenance are present. The URL-only capture and publication paths retain their existing requirements.
5. **Use DOI for paper matching and Zotero identity for import tracking.** Normalize bare identifiers and resolver URLs with DOI case equivalence in the shared matcher. Check every queue state and fully filed Paper records before adding an entry. Recognize a cited-only record as a publication target. For items without a DOI, check the library-scoped Zotero identity, then use the existing URL and corroborated citation evidence during authoring. Keep distinct DOIs as distinct publication versions and surface conflicting identity evidence for review before filing. [DOI Handbook](https://www.doi.org/doi-handbook/html/)

## Risks / Trade-offs

- The local API requires Zotero running with local access enabled during import. Report unavailable or disabled API access with the relevant preference and keep the intake unchanged.
- Attachment files may be linked, unreadable, or absent from disk. Resolve files through the documented local endpoint, accept only a readable PDF, and report item-specific failures. A retained copy makes later ingestion independent of attachment moves and edits.
- Existing Paper pages can lack a DOI. The existing authoring reconciliation still checks source URL and citation evidence. Ambiguous matches need review before creating or updating a page.

## Migration Plan

The importer adds a new checklist entry form and bundle storage. Existing URL-only inbox lines, captures, and Paper pages require no migration. Verify both entry forms in a disposable wiki before enabling the workflow on the working inbox.
