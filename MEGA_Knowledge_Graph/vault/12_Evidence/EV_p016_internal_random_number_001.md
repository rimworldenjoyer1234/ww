---
id: evidence-concept-internal-random-number
title: EV_p016_internal_random_number_001
type: evidence_chunk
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
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - Internal Random Number
---

# EV_p016_internal_random_number_001

## Evidence text
75. Internal random numbers are the final stage of the random numbers of an RNG that are ready to be output. 76. In the context of the CCN-PTRNG functionality class, internal random numbers correspond to the output of the post-processing component, if such a component is employed; otherwise, they correspond to the raw random numbers. 77. In the context of the CCN-HPTRNG and CCN-NPTRNG functionality classes, internal random numbers coincide with the output of the CCN-DRNG post- processing component. 78. In the context of the CCN-DRNG and CCN-EDRNG functionality classes, internal random numbers refer to the numbers generated when the DRNG produces the requested number of bits.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY. It supports [[Internal_Random_Number|Internal Random Number]].

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Internal_Random_Number|Internal Random Number]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Internal_Random_Number|Internal Random Number]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Internal_Random_Number|Internal Random Number]]

## Incoming edges
- [[Internal_Random_Number|Internal Random Number]] -> `evidenced_by`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
