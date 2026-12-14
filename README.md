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
