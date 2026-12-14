# Person

Use this definition for an identifiable author or researcher. Store the page in `People/<name>.md`. Use a stable, unambiguous name.

## Fields and relationships

Require an `entities` YAML list containing `"[[Meta/Entities/Person]]"`. An optional `aliases` list records alternate names supported by evidence. Link to authored Papers. Record each affiliation with its Organization and supporting paper. Keep distinct affiliations when papers report different ones.

## Worked example

`People/Example Researcher.md`

```markdown
---
entities: ["[[Meta/Entities/Person]]"]
---
# Example Researcher

The byline of [[Papers/Example Study]] lists [[Organizations/Example University]].
```
