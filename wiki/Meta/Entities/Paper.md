# Paper

Use this definition for a published or cited research work. Store the page in `Papers/<name>.md`. Use a stable, unambiguous name.

## Fields and relationships

Require an `entities` YAML list containing `"[[Meta/Entities/Paper]]"`. Record the original title in `title` when the filename differs. Optional fields include `aliases` (list of alternate titles), `doi` (bare identifier), `year`, and `authors` (ordered list of names as printed). A captured paper requires a link to its Markdown in Sources and a summary of its contribution. Use `source_url` for the URL supplied by ingestion when available. For Zotero imports, record the ticket's stable reference as `zotero_item` and copy a supplied DOI into `doi` in normalized bare form. The Zotero provenance record identifies the exact PDF attachment used. Link authors to People, publication venue to a Conference or Journal, topics to Concepts, and citations to Papers. Keep the supplied citation and bibliography text.

## Worked example

`Papers/Example Study.md`

```markdown
---
entities: ["[[Meta/Entities/Paper]]"]
---
# Example Study

Reported by [[People/Example Researcher]] in [[Conferences/Example Conference]].
```
