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
The workflow SHALL use `source-ingest` to produce a Markdown source distinct from authored wiki content, retain the original PDF when supplied, and preserve its source identity and conversion metadata. For a Zotero entry, it SHALL convert the retained attachment and record the originating Zotero item and attachment in provenance.

#### Scenario: Queued citation has a matching local PDF
- **WHEN** the citation ends in the URL for AAAI80-030.pdf and the matching file exists in the inbox
- **THEN** conversion uses the local PDF with its original URL and the paper page links to the saved Markdown

#### Scenario: Only the URL is supplied
- **WHEN** a queued PDF URL has no matching local file
- **THEN** the workflow attempts conversion using that URL and records the URL as provenance

#### Scenario: Capture contains no usable paper text
- **WHEN** conversion fails, yields empty text, or captures an access or error page
- **THEN** the entry is parked with the reason and no research claims are filed from that result

#### Scenario: Zotero is closed after queuing
- **WHEN** a Zotero entry is pending and its retained PDF is readable
- **THEN** the existing batch converts that PDF without querying Zotero or retrieving a publisher copy
- **AND** the published Paper page links to the converted source and the checklist marks the entry complete

#### Scenario: Retained attachment is missing or changed
- **WHEN** the retained PDF is missing or differs from the one recorded at import
- **THEN** the batch parks the entry with the reason and continues with later entries

### Requirement: Resume safely
The workflow SHALL reconcile repeated or interrupted processing by source identity and preserve unrelated queue edits and existing wiki content.

#### Scenario: Retry after interruption
- **WHEN** the capture was saved before an interruption and the entry is processed again
- **THEN** the workflow reuses the verified capture, completes outstanding wiki updates, and marks the entry complete once

#### Scenario: Duplicate queue entry
- **WHEN** two entries identify the same previously filed paper by source URL
- **THEN** both lines can reach completion with one capture, one paper page and one copy of each relationship

### Requirement: Queue papers from a Zotero collection
The workflow SHALL provide an explicit, read-only import from the Zotero Desktop personal library. It SHALL default to the `AI Wiki` collection, allow selection by collection key, preview per-item outcomes without writing, and append one pending checklist entry with a retained PDF for each eligible new paper when the user requests queuing.

#### Scenario: Collection contains three new papers with attached PDFs
- **WHEN** `AI Wiki` contains three eligible, distinct papers, each with one readable PDF attachment
- **THEN** the preview lists all three as ready and queuing creates one pending entry and retains one PDF for each paper
- **AND** the import leaves the Zotero collection and its files untouched

#### Scenario: Attachment needs attention
- **WHEN** a candidate paper has no PDF attachment, its PDF is unreadable, or it has multiple PDF attachments
- **THEN** the paper's outcome identifies the issue and the importer continues processing the other papers

#### Scenario: Collection cannot be resolved
- **WHEN** Zotero's local API is unavailable or the requested collection cannot be found or matched uniquely
- **THEN** the import reports the problem and leaves the inbox untouched

### Requirement: Preserve the identity of imported papers
The workflow SHALL retain Zotero item identity and bibliographic metadata with an imported entry. When Zotero supplies a usable DOI, the workflow SHALL store its normalized bare form in Paper frontmatter and use it to reconcile entries for the same publication version. It SHALL also recognize repeats by Zotero item identity and accept papers without DOIs.

#### Scenario: Paper or queue entry already exists
- **WHEN** an import encounters an item already queued or fully filed with the same DOI or Zotero item identity
- **THEN** it reports the existing entry or paper and creates no duplicate, even if the DOI uses a resolver URL or the attachment filename has changed

#### Scenario: Matching Paper page is a citation stub
- **WHEN** an imported paper matches a cited-only Paper page and has an eligible attachment
- **THEN** it can be queued for full-text ingestion and promoted at its existing path

#### Scenario: DOI and source URL are absent
- **WHEN** a paper has a readable attachment and Zotero supplies neither a DOI nor a source URL
- **THEN** the workflow can file it with Zotero provenance and omits the unavailable fields
- **AND** importing the same item again creates no duplicate
