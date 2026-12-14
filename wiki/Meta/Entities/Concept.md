# Concept

Use this definition for a research topic, method, technology or programming language. Store the page in `Concepts/<name>.md`. Use a stable, unambiguous name.

## Fields and relationships

Require an `entities` YAML list containing `"[[Meta/Entities/Concept]]"`. An optional `aliases` list records alternate names supported by evidence. Link to broader Concept pages and to Papers supporting the association. Include the evidence for each research claim.

## Worked example

`Concepts/Programming Languages.md`

```markdown
---
entities: ["[[Meta/Entities/Concept]]"]
---
# Programming Languages

Broader topic: [[Concepts/Technology]] (README taxonomy).
```
