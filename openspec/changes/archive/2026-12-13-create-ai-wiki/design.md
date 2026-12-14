# Design

## Context

The existing queue uses one checklist line per paper, with a free-form citation followed by a URL. Its seven URLs have matching PDF filenames in the inbox. The reference implementations supply three independent pieces: the public conversion API in `source-ingest/README.md`, the interview-free batch in `llm-wiki/README.md`, and the schema and instance examples in the HBSO vault's `Meta/Entities/`.

## Goals / Non-Goals

One headless invocation should leave reviewable Markdown changes and an outcome for each pending entry. Scheduling, Git publication, a rendered website and recursive acquisition of cited works are separate concerns.

## Decisions

1. **Keep the checklist as the user interface.** A repository-local `ingest-inbox` skill orchestrates capture and authorship. A Python helper parses the checklist marker and trailing URL, preserving the intervening citation verbatim. Splitting the citation on hyphens would corrupt titles such as "Million-Element NETL Machine." The helper selects the matching inbox PDF by URL basename when unambiguous and otherwise uses the URL when no copy exists.
2. **Use the public converter API.** Pin the released `source-ingest` dependency with `uv`. Call `convert(local_path, source_url=url)` for a paired copy or `convert(url)` for a remote source. Store the Markdown body verbatim in `wiki/Sources/` with a companion provenance record containing source URL, local path if present, converter, and acquisition method. Derive the capture key from the source URL. Keeping the author's summary on a separate page allows readers to inspect the conversion after subsequent edits.
3. **Model a cited paper and a captured paper as the same entity.** Use a stable path under `wiki/Papers/`. Retain the original bibliography text on the citing page. Resolve a DOI first, then an exact source URL, then a corroborated title, author and year. Promote an identifiable cited work in place when its full text arrives. Ambiguous citations remain text. Cite the capture section, bibliography entry or inbox citation for each new assertion. Surface conflicting evidence with its source.
4. **Make the vault describe itself.** Definitions live in `wiki/Meta/Entities/`. A Person page under `wiki/People/` includes `entities: ["[[Meta/Entities/Person]]"]`. Define allowed links and examples for each type. Paper pages link to authors, venues, concepts and cited works. Person pages can list paper-specific affiliations. Use Concept pages with broader-topic links to represent the README taxonomy. Use aliases with corroborating evidence to reuse a page, and disambiguate paths for distinct entities sharing a title.
5. **Publish each entry recoverably.** Serialize batch writers with a repository-local lock. Stage proposed file updates per entry, validate required fields and link targets, and journal intended writes with prior and resulting content hashes. Use atomic file replacement. On restart, finish outstanding writes whose prior hashes still match and skip writes already applied. Park conflicts for review and retain recovery data. Re-read the queue before updating the matching occurrence so concurrent additions survive. Mark completion last. An explicitly reopened parked line retries through the same path.

## Risks / Trade-offs

- Scanned proceedings may yield incomplete OCR. Reject empty or clearly unusable capture, retain the PDF, and record the reason for review.
- Title or name similarity can join distinct works or people. Prefer attributable identifiers and leave uncertain names as text.
- Conversion may require a first-run Docling model download. Document cache setup and verify local conversion before relying on a headless run.

## Migration Plan

Introduce schemas and tooling alongside the existing queue. Verify on a disposable copy of one queued citation and PDF, rerun it, and inspect the links and queue state. Running against the real inbox is a separate operator action.
