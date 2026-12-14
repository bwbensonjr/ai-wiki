# Tasks

## 1. Define the research wiki

- [x] 1.1 Create the six Markdown definitions under `wiki/Meta/Entities/`. Check each definition's example against its required fields, path and relationship rules.
- [x] 1.2 Seed the README's four named concepts. Follow the broader-topic link from Programming Languages to Technology and verify all four pages link to the Concept definition.

## 2. Read the inbox and convert papers

- [x] 2.1 Pin the released converter with uv, document PDF model cache setup, and verify a locked install can import the public conversion API.
- [x] 2.2 Parse existing checklist lines, preserving citation text and tracking duplicate occurrences. Exercise all seven existing line formats on a copy and verify a malformed pending entry produces a per-line error.
- [x] 2.3 Implement local PDF selection, URL fallback, Markdown capture and provenance. Verify converter arguments for both routes, unchanged input PDF bytes, and rejection of empty text and error pages.

## 3. Author and validate linked pages

- [x] 3.1 Add ingestion instructions for summarizing a captured paper, recording references and attributing claims. Verify a sample paper links to its capture, authors, supported affiliations, venue and topics.
- [x] 3.2 Implement schema-guided reconciliation and validation. Check a shared author with two affiliations, an ambiguous name, a citation promoted to a captured paper, and rejection of a dangling schema or relationship link.

## 4. Drain and recover the batch

- [x] 4.1 Add staging, writer locking and recoverable per-entry publication. Simulate interruption between file replacements and verify that retry finishes pending writes, preserves manual edits and produces no duplicate links.
- [x] 4.2 Wire the repository-local ingestion skill to the queue and document its headless invocation and retry procedure. Verify a mixed batch parks one failure, files the next paper, preserves appended lines and skips completed entries on rerun.
- [x] 4.3 Run the documented entry point against a disposable queue with a copy of AAAI80-030.pdf and its citation. Inspect the Markdown, provenance, paper page, linked entities and completed line. Run it again and verify the wiki contents are identical.
