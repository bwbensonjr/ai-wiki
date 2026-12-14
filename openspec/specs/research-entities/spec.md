# research-entities Specification

## Purpose

Connect findings and citations across AI papers using shared, documented entity types and traceable relationships.

## Requirements

### Requirement: Describe each entity type in Markdown
The wiki SHALL provide a Markdown schema for Paper, Person, Organization, Conference, Journal and Concept. Each schema SHALL describe when to use it, page location, required and optional fields, relationship targets and a worked example. Each instance SHALL carry an `entities` YAML list linking to its governing definitions.

#### Scenario: Inspect a person page
- **WHEN** a reader follows the person's schema link
- **THEN** the definition explains how to record aliases, associate a person with a paper, and attribute an affiliation to its source

### Requirement: File evidence-backed relationships
Ingestion SHALL use the supplied reference and paper text to record the paper's bibliographic details, summarize its contribution and link supported authors, affiliations, publication venue and concepts. Entity updates SHALL identify the supporting paper or supplied citation and retain existing sourced information.

#### Scenario: A second paper shares an author but gives a different affiliation
- **WHEN** both papers identify the same author and each names a different affiliation
- **THEN** both paper pages link to the same Person and each affiliation remains traceable to its own paper

#### Scenario: Venue is unknown
- **WHEN** the supplied reference and paper omit the publication venue
- **THEN** the paper page leaves the venue unspecified

### Requirement: Organize concepts by topic
The Concept schema SHALL support broader-topic links, including Knowledge Representation, Natural Language Processing, Technology and Programming Languages under Technology.

#### Scenario: A paper discusses a programming language
- **WHEN** a paper substantively describes a specific programming language
- **THEN** the paper links to the language concept and readers can navigate through Programming Languages to Technology

### Requirement: Reconcile entities and references
Ingestion SHALL reuse identifiable entities across papers, retain unresolved mentions as attributed text, and preserve bibliographic references to works whose full text has yet to enter the wiki.

#### Scenario: A cited paper is later ingested
- **WHEN** a bibliography identifies a work unambiguously and a later inbox entry supplies its full paper
- **THEN** the existing cited-work record gains the capture and summary and earlier citation links still resolve

#### Scenario: An abbreviated name has multiple plausible matches
- **WHEN** a reference gives initials shared by two existing people and supplies insufficient evidence to distinguish them
- **THEN** the citing page preserves the original reference text and leaves the identity unresolved
