---
id: concept-instantiate-a-drng
title: Instantiate a DRNG
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 16
page_end: 16
section_refs:
  - 1 INTRODUCTION
  - 1.4 GLOSSARY
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Instantiate a DRNG

## Definition
71. Instantiating a DRNG refers to initializing the DRNG. The instantiation process begins by acquiring seed material which may be combined with a personalization string to generate a seed. This seed is then used to create the initial internal state of the DRNG. 72. Each DRNG instance finalizes with an unistantiation process.

## Role in Source Document
This concept is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p016_instantiate_a_drng_001]]

## Evidence
- Pages 16 to 16: 71. Instantiating a DRNG refers to initializing the DRNG. The instantiation process begins by acquiring seed material which may be combined with a personalization string to generate a seed. This seed is then used to create the initial internal state of the DRNG. 72. Each DRNG instance finalizes with an unistantiation process.
- Evidence notes: [[EV_p016_instantiate_a_drng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p016_instantiate_a_drng_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p016_instantiate_a_drng_001]] -> `references`
