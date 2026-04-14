---
id: concept-raw-random-numbers
title: Raw Random Numbers
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 20
page_end: 20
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

# Raw Random Numbers

## Definition
101. Raw random numbers are digitalized discrete values (usually bits, bit strings, or integers) that are derived at discrete points in time from a noise source of a PTRNG or NPTRNG. Raw random numbers have not been post-processed; they are the output of the digitization component of the noise source.

## Role in Source Document
This concept is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: [[SP800-90B_Raw_data|Raw data]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p020_raw_random_numbers_001]]

## Evidence
- Pages 20 to 20: 101. Raw random numbers are digitalized discrete values (usually bits, bit strings, or integers) that are derived at discrete points in time from a noise source of a PTRNG or NPTRNG. Raw random numbers have not been post-processed; they are the output of the digitization component of the noise source.
- Evidence notes: [[EV_p020_raw_random_numbers_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p020_raw_random_numbers_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `partially_equivalent_to` -> [[SP800-90B_Raw_data|Raw data]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[Digitizer]] -> `outputs`
- [[EV_p020_raw_random_numbers_001]] -> `references`
- [[Post-Processing_Component|Post-Processing Component]] -> `uses`
