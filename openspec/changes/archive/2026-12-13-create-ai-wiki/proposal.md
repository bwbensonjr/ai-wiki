# Proposal

## Why

The inbox already pairs seven AAAI papers with bibliographic descriptions. Converting each paper once and linking its authors, venues, references and concepts will let readers follow a research thread across papers while retaining the evidence behind each connection.

## What Changes

- Drain the existing Markdown checklist unattended, prefer an available local PDF, and use `source-ingest` to produce a traceable Markdown copy.
- File a page for each paper. Use its supplied citation, text and bibliography to maintain shared entities and distinguish cited work from papers available in full.
- Give each kind of entity a Markdown definition that describes its fields, location, evidence and linking conventions.
- Record a durable outcome per entry so one failed conversion can be corrected and retried independently.

## Capabilities

### New Capabilities

- `paper-ingestion` covers unattended queue processing, conversion, provenance and recovery.
- `research-entities` covers schema definitions, paper and reference records, identity resolution and evidence-backed relationships.

### Modified Capabilities

## Impact

Adds a local Markdown wiki, an inbox ingestion skill and supporting tooling to this repository. The runtime depends on `source-ingest` and its PDF backend. The sibling wikis supply workflow and schema examples. Hosting, scheduled execution and automatic Git publication are outside this proposal.
