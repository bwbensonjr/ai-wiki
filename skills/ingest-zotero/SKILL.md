---
name: ingest-zotero
description: Import papers and their attached PDFs from Zotero Desktop into AI Wiki, then file them through the existing inbox workflow. Use when asked to ingest a Zotero collection.
---

Run from the AI Wiki repository root. The importer defaults to the `AI Wiki` collection in the local Zotero personal library. If the user supplies a collection key, add `--collection-key KEY` to both import commands. If the user supplies a disposable wiki, pass `--root <absolute workspace>` before the subcommand throughout the workflow.

1. Run `.venv/bin/python -m ai_wiki import-zotero` and read the per-item preview. If the user requested only a preview, report the results and stop. If the command fails, report the error and stop. For local API access errors, check that Zotero Desktop is open and that **Allow other applications on this computer to communicate with Zotero** is enabled under **Settings > Advanced**.
2. Run `.venv/bin/python -m ai_wiki import-zotero --enqueue`. The importer handles duplicates and reports skipped items and conflicts individually. Use the enqueue output to determine what was queued. If the command fails, report the error and stop.
3. Read and follow the [ingest-inbox skill](../ingest-inbox/SKILL.md) in the current session. It drains all pending inbox entries, including previously queued entries, even when the import adds no new papers.
4. Report the papers queued and filed, any that were already queued or filed, and any skipped, conflicting, or parked with their reasons.
