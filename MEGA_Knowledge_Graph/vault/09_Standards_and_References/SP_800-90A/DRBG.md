---
id: sp90a-concept-drbg
title: DRBG
type: concept
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 8
page_end: 8
section_refs:
  - 7 Functional Model of a DRBG
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# DRBG

## Definition
B.3.2 Instantiation of CTR_DRBG Using a Derivation Function ............................. 81

## Role in Source Document
This concept is grounded in SP 800-90A Rev. 1 and traced to 7 Functional Model of a DRBG.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[DRBG_Mechanism|DRBG Mechanism]], [[Randomness_Source|Randomness Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p008_drbg_001]]

## Evidence
- Pages 8 to 8: B.3.2 Instantiation of CTR_DRBG Using a Derivation Function ............................. 81
- Evidence notes: [[EV_90A_p008_drbg_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_90A_p008_drbg_001]]
- `uses` -> [[DRBG_Mechanism|DRBG Mechanism]]
- `uses` -> [[Randomness_Source|Randomness Source]]

## Incoming edges
- [[EV_90A_p008_drbg_001]] -> `references`
- [[CCN-DRNG]] -> `related_to`
- [[CCN-EDRNG]] -> `related_to`
- [[Figure_1_DRBG_Functional_Model|Figure 1. DRBG Functional Model]] -> `summarizes`
- [[Figure_2_DRBG_Instantiation|Figure 2. DRBG Instantiation]] -> `summarizes`
