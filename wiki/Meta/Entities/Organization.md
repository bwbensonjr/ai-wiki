# Organization

Use this definition for an institution, laboratory or company identified in a paper. Store the page in `Organizations/<name>.md`. Use a stable, unambiguous name.

## Fields and relationships

Require an `entities` YAML list containing `"[[Meta/Entities/Organization]]"`. An optional `aliases` list records alternate names supported by evidence. Link to affiliated People and the Paper naming the affiliation. Use aliases for evidenced abbreviations.

## Worked example

`Organizations/Example University.md`

```markdown
---
entities: ["[[Meta/Entities/Organization]]"]
---
# Example University

[[Papers/Example Study]] lists this affiliation for [[People/Example Researcher]].
```
