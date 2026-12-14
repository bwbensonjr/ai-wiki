# Conference

Use this definition for a research meeting or proceedings venue. Store the page in `Conferences/<name>.md`. Use a stable, unambiguous name.

## Fields and relationships

Require an `entities` YAML list containing `"[[Meta/Entities/Conference]]"`. An optional `aliases` list records alternate names supported by evidence. Link papers to the edition identified by the citation. Use the year to distinguish editions when supplied.

## Worked example

`Conferences/Example Conference.md`

```markdown
---
entities: ["[[Meta/Entities/Conference]]"]
---
# Example Conference

The supplied proceedings citation places [[Papers/Example Study]] here.
```
