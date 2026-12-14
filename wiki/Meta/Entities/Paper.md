# Paper

Use this definition for a published or cited research work. Store the page in `Papers/<name>.md`. Use a stable, unambiguous name.

## Fields and relationships

Require an `entities` YAML list containing `"[[Meta/Entities/Paper]]"`. Record the original title in `title` when the filename differs. Optional fields include `aliases` (list of alternate titles), `doi` (bare identifier), `year`, and `authors` (ordered list of names as printed). A captured paper requires `source_url`, a link to its Markdown in Sources and a summary of its contribution. Link authors to People, publication venue to a Conference or Journal, topics to Concepts, and citations to Papers. Keep the supplied citation and bibliography text.

## Worked example

`Papers/Example Study.md`

```markdown
---
entities: ["[[Meta/Entities/Paper]]"]
---
# Example Study

Reported by [[People/Example Researcher]] in [[Conferences/Example Conference]].
```
