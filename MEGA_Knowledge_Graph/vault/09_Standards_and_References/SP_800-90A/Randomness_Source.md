---
id: sp90a-component-randomness-source
title: Randomness Source
type: component
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 10
page_end: 10
section_refs:
  - 8.6.5 Randomness Source
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - component
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Randomness Source

## Definition
8.6.5 Randomness Source

A DRBG mechanism requires an approved randomness source during instantiation and reseeding, including whenever prediction resistance is requested (see Section 8.8). This input is requested using the Get_entropy_input function introduced in Section 9 and is specified in more detail in [SP 800-90C]. An approved randomness source is an entropy source that conforms to [SP 800-90B], or an RBG that conforms to [SP 800-90C] − either a DRBG or an NRBG.

## Role in Source Document
This component is grounded in SP 800-90A Rev. 1 and traced to 8.6.5 Randomness Source.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[Entropy_Input|Entropy Input]], [[SP800-90B_Entropy_source|Entropy source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p010_randomness_source_001]]

## Evidence
- Pages 10 to 10: 8.6.5 Randomness Source A DRBG mechanism requires an approved randomness source during instantiation and reseeding, including whenever prediction resistance is requested (see Section 8.8). This input is requested using the Get_entropy_input function introduced in Section 9 and is specified in more detail in [SP 800-90C]. An approved randomness source is an entropy source that conforms to [SP 800-90B], or an RBG that conforms to [SP 800-90C] − either a DRBG or an NRBG.
- Evidence notes: [[EV_90A_p010_randomness_source_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[8.6.5_Randomness_Source|8.6.5 Randomness Source]]
- `evidenced_by` -> [[EV_90A_p010_randomness_source_001]]
- `maps_to` -> [[SP800-90B_Entropy_source|Entropy source]]
- `produces` -> [[Entropy_Input|Entropy Input]]

## Incoming edges
- [[8.6.5_Randomness_Source|8.6.5 Randomness Source]] -> `defines`
- [[EV_90A_p010_randomness_source_001]] -> `references`
- [[Figure_1_DRBG_Functional_Model|Figure 1. DRBG Functional Model]] -> `summarizes`
- [[DRBG]] -> `uses`
