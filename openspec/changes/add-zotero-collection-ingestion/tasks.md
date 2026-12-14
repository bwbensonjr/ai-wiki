# Tasks

## 1. Zotero collection intake

- [x] 1.1 Add the loopback API reader and attachment resolver. Use fixture responses to verify collection discovery by name and key, top-level papers with child PDFs, and clear outcomes for disabled access, ambiguous collections, and missing or multiple PDFs.
- [x] 1.2 Implement shared DOI normalization and import matching against the queue and filed papers. Test DOI resolver and bare forms, Zotero identity without a DOI, conflicting supplied identifiers, and a cited-only record eligible for promotion.
- [x] 1.3 Add `import-zotero` preview and `--enqueue`, with durable bundles and checklist appends under the existing writer lock. Test that preview writes nothing, three fresh papers queue once, a retry reuses a committed bundle after interruption, and manual checklist edits are preserved. Document the desktop setting, commands, and item outcomes in the README.

## 2. Capture and file Zotero entries

- [x] 2.1 Teach the existing batch to recognize a Zotero checklist entry, verify its retained PDF, and capture it with `source-ingest`. Test conversion with Zotero unavailable, missing or changed PDFs, and the existing URL-only path.
- [x] 2.2 Carry citation metadata and Zotero provenance through staging, paper matching, and journaled publication. Update the Paper definition and ingestion instructions to document DOI and source fields. Verify successful publication with and without a DOI or source URL, promotion of a cited-only paper, and recovery without duplicate captures or wiki pages.

## 3. Verify the complete workflow

- [x] 3.1 Use the user's three-paper `AI Wiki` collection when available, or a representative collection with three attached PDFs, against a disposable wiki. Verify the preview, enqueue, and filing outcomes, inspect the saved Paper metadata and source provenance, and repeat the import to confirm it queues no duplicates.
