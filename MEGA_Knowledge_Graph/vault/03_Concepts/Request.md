---
id: concept-request
title: Request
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

# Request

## Definition
104. Operation of a DRNG to generate a requested amount of random numbers that is completed by the update of the state transition function. 105. Upon receiving an external request from the consuming application, the DRNG outputs the desired number of random bits. This operation usually consists of concatenating shorter internal random numbers produced by a “core function” to a larger sequence. Many DRNG designs only produce a sequence of internal random numbers of a fixed bit size. Depending on the size of the internal random numbers in bits, the DRNG internally generates one or several internal random numbers to piece together the desired number of random bits. 106. Other DRNG designs, such as the NIST-approved Deterministic random bit generators (DRBGs), allow for generating random bits of different lengths.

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
- Evidence: [[EV_p020_request_001]]

## Evidence
- Pages 20 to 20: 104. Operation of a DRNG to generate a requested amount of random numbers that is completed by the update of the state transition function. 105. Upon receiving an external request from the consuming application, the DRNG outputs the desired number of random bits. This operation usually consists of concatenating shorter internal random numbers produced by a “core function” to a larger sequence. Many DRNG designs only produce a sequence of internal random numbers of a fixed bit size. Depending on the size of the internal random numbers in bits, the DRNG internally generates one or several int...
- Evidence notes: [[EV_p020_request_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p020_request_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p020_request_001]] -> `references`
