---
id: concept-internal-random-number
title: Internal Random Number
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 16
page_end: 17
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

# Internal Random Number

## Definition
75. Internal random numbers are the final stage of the random numbers of an RNG that are ready to be output. 76. In the context of the CCN-PTRNG functionality class, internal random numbers correspond to the output of the post-processing component, if such a component is employed; otherwise, they correspond to the raw random numbers. 77. In the context of the CCN-HPTRNG and CCN-NPTRNG functionality classes, internal random numbers coincide with the output of the CCN-DRNG post- processing component. 78. In the context of the CCN-DRNG and CCN-EDRNG functionality classes, internal random numbers refer to the numbers generated when the DRNG produces the requested number of bits.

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
- Evidence: [[EV_p016_internal_random_number_001]]

## Evidence
- Pages 16 to 17: 75. Internal random numbers are the final stage of the random numbers of an RNG that are ready to be output. 76. In the context of the CCN-PTRNG functionality class, internal random numbers correspond to the output of the post-processing component, if such a component is employed; otherwise, they correspond to the raw random numbers. 77. In the context of the CCN-HPTRNG and CCN-NPTRNG functionality classes, internal random numbers coincide with the output of the CCN-DRNG post- processing component. 78. In the context of the CCN-DRNG and CCN-EDRNG functionality classes, internal random numbe...
- Evidence notes: [[EV_p016_internal_random_number_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p016_internal_random_number_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p016_internal_random_number_001]] -> `references`
