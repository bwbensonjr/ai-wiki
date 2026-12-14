# AI Wiki

An LLM-managed wiki for ingesting and connecting knowledge from AI papers.

## Principles 

- Ingest raw paper PDFs and produce a Markdown version.
- Process the reference and the paper and update the knowledge based
  entities and link to existing entities.
- The primary things we want to keep track of in the knowledge base entities are:
  - People (paper writers, researchers)
  - Organizations (insitutions or companies where the researchers are affiliated)
  - Conferences
  - Journals 
  - Concepts
    - Knowledge Representation
    - Natural Language Processing
    - Technology
      - Programming Languages 
- Entity types should have a schema Markdown file with its schema and
  a description of how it should be used and linked to other things.

## Setup

From the repository root, run `uv sync --locked --python 3.13`. The lockfile pins the v0.1.0 release of source-ingest. Local PDF conversion uses Docling. Allow its model downloads on the first run and keep the Hugging Face cache writable (set `HF_HOME` to choose a location). Warm the cache with a sample PDF before running offline. URL-only entries also require network access.

## Queue papers from Zotero

Run `$ingest-zotero` in Codex to preview the collection, queue eligible PDFs, and file pending inbox entries in one run.

Open Zotero Desktop and enable **Allow other applications on this computer to communicate with Zotero** under **Settings > Advanced**. Add papers with one local PDF attachment each to the `AI Wiki` collection in your personal library.

```sh
.venv/bin/python -m ai_wiki import-zotero
.venv/bin/python -m ai_wiki import-zotero --enqueue
```

The first command previews each paper's outcome. The second copies eligible PDFs and citation metadata into `inbox/zotero/` and adds pending entries to the checklist. Both commands accept `--collection-key KEY` to select another collection or resolve duplicate collection names. Papers already queued or filed are reported, and missing, unreadable, or multiple PDFs are reported per item. Resolve attachment issues in Zotero and re-run the import.

Once the PDFs are queued, run the usual ingestion workflow. Zotero can be closed at that point.

## File queued papers

For a manually queued source, add one line to `inbox/inbox.md` ending with its source URL. For a local copy, put the matching PDF basename beside the checklist. For example:

```markdown
- [ ] 1980 AAAI Conference Proceedings - Pathology on Game Trees: A Summary of Results - Dana S. Nau - https://cdn.aaai.org/AAAI/1980/AAAI80-030.pdf
```

Run `$ingest-inbox` in Codex from this repository, or start it headlessly:

```sh
codex exec --sandbox workspace-write '$ingest-inbox'
```

The skill starts with `.venv/bin/python -m ai_wiki next`, reads the capture and entity definitions, then stages pages and calls `publish` for each usable paper. For a disposable wiki, use `.venv/bin/python -m ai_wiki --root /absolute/path/to/copy next` and pass the same root to each subsequent command. Copy the wiki and inbox into that directory first. Full authoring instructions live in [the ingestion skill](skills/ingest-inbox/SKILL.md).

The queue marks filed entries `[x]` and parks failures with `[!]` and a reason. After correcting a problem, change its marker to `[ ]` to retry. Restart the skill after an interruption. Conflict drafts are retained under the ticket directory in `.ai-wiki/` for comparison. The wiki stores converted text in `wiki/Sources/<paper title>.md` and provenance in the matching `.json` file. The helper replaces filename-unsafe punctuation with a hyphen and adds a numeric suffix if distinct sources share a title. The wiki keeps the published records in `wiki/Papers/`, and the six entity definitions in `wiki/Meta/Entities/`.

Run the regression checks with `.venv/bin/python -m unittest discover -s tests -v`.
