---
id: concept-intermediate-random-number
title: Intermediate Random Number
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

# Intermediate Random Number

## Definition
73. In the context of the CCN-HPTRNG functionality class, intermediate random numbers are the random numbers input to the DRNG post-processing component. They coincide with the internal random numbers of the CCN-PTRNG inner PTRNG component. 74. In the context of the CCN-NPTRNG functionality class, the intermediate random numbers are the output data of the entropy pool and the input data for cryptographic post-processing.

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
- Evidence: [[EV_p016_intermediate_random_number_001]]

## Evidence
- Pages 16 to 16: 73. In the context of the CCN-HPTRNG functionality class, intermediate random numbers are the random numbers input to the DRNG post-processing component. They coincide with the internal random numbers of the CCN-PTRNG inner PTRNG component. 74. In the context of the CCN-NPTRNG functionality class, the intermediate random numbers are the output data of the entropy pool and the input data for cryptographic post-processing.
- Evidence notes: [[EV_p016_intermediate_random_number_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p016_intermediate_random_number_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p016_intermediate_random_number_001]] -> `references`
- [[Intermediate_Random_Numbers|Intermediate Random Numbers]] -> `related_to`
