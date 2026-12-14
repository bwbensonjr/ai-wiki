# Journal

Use this definition for a scholarly periodical. Store the page in `Journals/<name>.md`. Use a stable, unambiguous name.

## Fields and relationships

Require an `entities` YAML list containing `"[[Meta/Entities/Journal]]"`. An optional `aliases` list records alternate names supported by evidence. Link published Papers. Record volume and issue with the paper citation when known.

## Worked example

`Journals/Example Journal.md`

```markdown
---
entities: ["[[Meta/Entities/Journal]]"]
---
# Example Journal

The publication line in [[Papers/Example Article]] names this journal.
```
