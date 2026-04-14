---
id: test-ccn-nptrng-design-sources
title: CCN-NPTRNG-DESIGN/Sources
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 83
page_end: 83
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.1 DESIGN REVIEW
  - 4.4.1.1.1 Noise Sources
requirement_ids: []
task_ids:
  - CCN-NPTRNG-DESIGN
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# CCN-NPTRNG-DESIGN/Sources

## Procedural description
CCN-NPTRNG-DESIGN/Sources Inputs

Verify (using I_TDS_NP and I_IMP_NP) that: I_TDS_NP - The TOE collects raw random numbers from different non- I_IMP_NP physical noise sources.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.1 Noise Sources. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[NPTRNG.01]]
- Inputs: [[I_IMP_NP]], [[I_TDS_NP]]
- Tasks: None recorded.
- Tests: [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]], [[CCN-NPTRNG-DESIGN]]
- Standards: None recorded.
- Evidence: [[EV_p083_ccn_nptrng_design_sources_001]]

## Evidence
- Pages 83 to 83: CCN-NPTRNG-DESIGN/Sources Inputs Verify (using I_TDS_NP and I_IMP_NP) that: I_TDS_NP - The TOE collects raw random numbers from different non- I_IMP_NP physical noise sources.
- Evidence notes: [[EV_p083_ccn_nptrng_design_sources_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_52_Noise_Source_Conditions|Note 52 [Noise Source Conditions]]]
- `evidenced_by` -> [[EV_p083_ccn_nptrng_design_sources_001]]
- `part_of` -> [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]]
- `requires_input` -> [[I_IMP_NP]]
- `requires_input` -> [[I_TDS_NP]]
- `validates` -> [[NPTRNG.01]]

## Incoming edges
- [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]] -> `has_test`
- [[CCN-NPTRNG-DESIGN]] -> `has_test`
- [[EV_p083_ccn_nptrng_design_sources_001]] -> `references`
- [[Table_22_Noise_Sources_Notes|Table 22. Noise Sources – Notes]] -> `summarizes`
- [[NPTRNG.01]] -> `validated_by`
