# paper-ingestion Specification

## Purpose

Turn queued research papers into traceable Markdown sources and file them in the wiki in an unattended batch.

## Requirements

### Requirement: Drain the existing checklist
The ingestion workflow SHALL process pending entries in `inbox/inbox.md` without an interview, preserve their descriptions, and report each outcome on its original line.

#### Scenario: Batch contains a failed entry
- **WHEN** the first pending entry fails and a later entry files successfully
- **THEN** the first line is marked `[!]` with a reason and the later line is marked `[x]` after its source, paper page and entity updates are validated and saved
- **AND** completed and parked lines are skipped on subsequent runs until explicitly reopened

### Requirement: Capture the paper through source-ingest
The workflow SHALL use `source-ingest` to produce a Markdown source distinct from authored wiki content, retain the original PDF when supplied, and preserve its source identity and conversion metadata.

#### Scenario: Queued citation has a matching local PDF
- **WHEN** the citation ends in the URL for AAAI80-030.pdf and the matching file exists in the inbox
- **THEN** conversion uses the local PDF with its original URL and the paper page links to the saved Markdown

#### Scenario: Only the URL is supplied
- **WHEN** a queued PDF URL has no matching local file
- **THEN** the workflow attempts conversion using that URL and records the URL as provenance

#### Scenario: Capture contains no usable paper text
- **WHEN** conversion fails, yields empty text, or captures an access or error page
- **THEN** the entry is parked with the reason and no research claims are filed from that result

### Requirement: Resume safely
The workflow SHALL reconcile repeated or interrupted processing by source identity and preserve unrelated queue edits and existing wiki content.

#### Scenario: Retry after interruption
- **WHEN** the capture was saved before an interruption and the entry is processed again
- **THEN** the workflow reuses the verified capture, completes outstanding wiki updates, and marks the entry complete once

#### Scenario: Duplicate queue entry
- **WHEN** two entries identify the same previously filed paper by source URL
- **THEN** both lines can reach completion with one capture, one paper page and one copy of each relationship
