---
id: evidence-sp90a-section-8-6-5-randomness-source
title: EV_90A_p028_8_6_5_randomness_source_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 28
page_end: 28
section_refs:
  - 8.6.5 Randomness Source
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 8.6.5 Randomness Source
---

# EV_90A_p028_8_6_5_randomness_source_001

## Evidence text
8.6.5 Randomness Source

A DRBG mechanism requires an approved randomness source during instantiation and reseeding, including whenever prediction resistance is requested (see Section 8.8). This input is requested using the Get_entropy_input function introduced in Section 9 and is specified in more detail in [SP 800-90C]. An approved randomness source is an entropy source that conforms to [SP 800-90B], or an RBG that conforms to [SP 800-90C] − either a DRBG or an NRBG.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 8.6.5 Randomness Source. It supports [[8.6.5_Randomness_Source|8.6.5 Randomness Source]].

## Relations
- Parent: [[8.6.5_Randomness_Source|8.6.5 Randomness Source]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[8.6.5_Randomness_Source|8.6.5 Randomness Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[8.6.5_Randomness_Source|8.6.5 Randomness Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[8.6.5_Randomness_Source|8.6.5 Randomness Source]]

## Incoming edges
- [[8.6.5_Randomness_Source|8.6.5 Randomness Source]] -> `evidenced_by`
- [[8.6.5_Randomness_Source|8.6.5 Randomness Source]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
