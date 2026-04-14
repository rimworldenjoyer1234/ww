---
id: evidence-concept-request
title: EV_p020_request_001
type: evidence_chunk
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
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - Request
---

# EV_p020_request_001

## Evidence text
104. Operation of a DRNG to generate a requested amount of random numbers that is completed by the update of the state transition function. 105. Upon receiving an external request from the consuming application, the DRNG outputs the desired number of random bits. This operation usually consists of concatenating shorter internal random numbers produced by a “core function” to a larger sequence. Many DRNG designs only produce a sequence of internal random numbers of a fixed bit size. Depending on the size of the internal random numbers in bits, the DRNG internally generates one or several internal random numbers to piece together the desired number of random bits. 106. Other DRNG designs, such as the NIST-approved Deterministic random bit generators (DRBGs), allow for generating random bits of different lengths.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY. It supports [[Request]].

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Request]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Request]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Request]]

## Incoming edges
- [[Request]] -> `evidenced_by`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
