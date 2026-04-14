---
id: test-ccn-nptrng-design-drng
title: CCN-NPTRNG-DESIGN/DRNG
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 87
page_end: 87
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.1 DESIGN REVIEW
  - 4.4.1.1.3 DRNG Component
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

# CCN-NPTRNG-DESIGN/DRNG

## Procedural description
CCN-NPTRNG-DESIGN/DRNG Inputs

Perform an evaluation in accordance with the present methodology to confirm that the DRNG post-processing component implemented by the TOE belongs to the CCN- I_VQ_DRNG DRNG functionality class. I_90A Additionally, verify, in the context of DRNG evaluation, that I_IMP_DRNG the TOE inputs its intermediate random numbers into the DRNG post-processing component by its reseeding procedure or as additional input and that the TOE complies with the specific note listed in Table 24.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.3 DRNG Component. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[NPTRNG.03]]
- Inputs: [[I_90A]], [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]], [[CCN-NPTRNG-DESIGN]]
- Standards: None recorded.
- Evidence: [[EV_p087_ccn_nptrng_design_drng_001]]

## Evidence
- Pages 87 to 87: CCN-NPTRNG-DESIGN/DRNG Inputs Perform an evaluation in accordance with the present methodology to confirm that the DRNG post-processing component implemented by the TOE belongs to the CCN- I_VQ_DRNG DRNG functionality class. I_90A Additionally, verify, in the context of DRNG evaluation, that I_IMP_DRNG the TOE inputs its intermediate random numbers into the DRNG post-processing component by its reseeding procedure or as additional input and that the TOE complies with the specific note listed in Table 24.
- Evidence notes: [[EV_p087_ccn_nptrng_design_drng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_56_Fresh_Entropy|Note 56 [Fresh Entropy]]]
- `evidenced_by` -> [[EV_p087_ccn_nptrng_design_drng_001]]
- `part_of` -> [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[NPTRNG.03]]

## Incoming edges
- [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]] -> `has_test`
- [[CCN-NPTRNG-DESIGN]] -> `has_test`
- [[EV_p087_ccn_nptrng_design_drng_001]] -> `references`
- [[Table_24_DRNG_Component_Notes|Table 24. DRNG Component – Notes]] -> `summarizes`
- [[NPTRNG.03]] -> `validated_by`
