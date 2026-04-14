---
id: concept-conceptual-atomicity
title: Conceptual Atomicity
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 12
page_end: 12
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

# Conceptual Atomicity

## Definition
30. The requests of a DRNG satisfy the condition of conceptual atomicity if the DRNG finishes every request by the application of the state transition function before any of the requested bits are used (are output or, at least, can be used by the application). 31. In the context of CPU instructions, “atomic” refers to operations that are no interruptible by other operations.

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
- Evidence: [[EV_p012_conceptual_atomicity_001]]

## Evidence
- Pages 12 to 12: 30. The requests of a DRNG satisfy the condition of conceptual atomicity if the DRNG finishes every request by the application of the state transition function before any of the requested bits are used (are output or, at least, can be used by the application). 31. In the context of CPU instructions, “atomic” refers to operations that are no interruptible by other operations.
- Evidence notes: [[EV_p012_conceptual_atomicity_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p012_conceptual_atomicity_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p012_conceptual_atomicity_001]] -> `references`
- [[Health_Tests|Health Tests]] -> `related_to`
