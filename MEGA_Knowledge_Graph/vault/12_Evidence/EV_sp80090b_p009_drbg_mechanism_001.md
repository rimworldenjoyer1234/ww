---
id: evidence-sp90b-concept-drbg-mechanism
title: EV_sp80090b_p009_drbg_mechanism_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 9
page_end: 9
section_refs:
  - Glossary
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - DRBG mechanism
---

# EV_sp80090b_p009_drbg_mechanism_001

## Evidence text
The portion of an RBG that includes the functions necessary to instantiate and uninstantiate the RBG, generate pseudorandom bits, (optionally) reseed the RBG and test the health of the DRBG mechanism. Approved DRBG mechanisms are specified in SP 800-90A.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to Glossary. It supports [[SP800-90B_DRBG_mechanism|DRBG mechanism]].

## Relations
- Parent: [[SP800-90B_Glossary|Glossary]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_DRBG_mechanism|DRBG mechanism]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_DRBG_mechanism|DRBG mechanism]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_DRBG_mechanism|DRBG mechanism]]

## Incoming edges
- [[SP800-90B_DRBG_mechanism|DRBG mechanism]] -> `evidenced_by`
- [[SP800-90B_Glossary|Glossary]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
