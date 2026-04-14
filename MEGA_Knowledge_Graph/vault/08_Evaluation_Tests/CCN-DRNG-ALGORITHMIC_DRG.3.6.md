---
id: test-ccn-drng-algorithmic-drg-3-6
title: CCN-DRNG-ALGORITHMIC/DRG.3.6
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 112
page_end: 112
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.6 Backward Secrecy
requirement_ids: []
task_ids:
  - CCN-DRNG-ALGORITHMIC
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-DRNG
extraction_confidence: high
---

# CCN-DRNG-ALGORITHMIC/DRG.3.6

## Procedural description
CCN-DRNG-ALGORITHMIC/DRG.3.6 Inputs

Review I_VQ_DRNG to verify that: - The TOE provides backward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 39.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.6 Backward Secrecy. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.6_Backward_Secrecy|5.4.1.3.6 Backward Secrecy]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.10]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.3.6_Backward_Secrecy|5.4.1.3.6 Backward Secrecy]], [[CCN-DRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p112_ccn_drng_algorithmic_drg_3_6_001]]

## Evidence
- Pages 112 to 112: CCN-DRNG-ALGORITHMIC/DRG.3.6 Inputs Review I_VQ_DRNG to verify that: - The TOE provides backward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 39.
- Evidence notes: [[EV_p112_ccn_drng_algorithmic_drg_3_6_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p112_ccn_drng_algorithmic_drg_3_6_001]]
- `part_of` -> [[5.4.1.3.6_Backward_Secrecy|5.4.1.3.6 Backward Secrecy]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.10]]

## Incoming edges
- [[5.4.1.3.6_Backward_Secrecy|5.4.1.3.6 Backward Secrecy]] -> `has_test`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p112_ccn_drng_algorithmic_drg_3_6_001]] -> `references`
- [[Table_39_Backward_Secrecy_Notes|Table 39. Backward Secrecy – Notes]] -> `summarizes`
- [[DRNG.10]] -> `validated_by`
