---
id: test-ccn-edrng-algorithmic-drg-3-6
title: CCN-EDRNG-ALGORITHMIC/DRG.3.6
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 126
page_end: 126
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.6 Backward Secrecy
requirement_ids: []
task_ids:
  - CCN-EDRNG-ALGORITHMIC
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# CCN-EDRNG-ALGORITHMIC/DRG.3.6

## Procedural description
CCN-EDRNG-ALGORITHMIC/DRG.3.6 Inputs

Review I_VQ_DRNG to verify that: - The TOE provides backward secrecy on the granularity I_VQ_DRNG level of internal random numbers.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.6 Backward Secrecy. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.6_Backward_Secrecy|6.4.1.3.6 Backward Secrecy]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.10]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.3.6_Backward_Secrecy|6.4.1.3.6 Backward Secrecy]], [[CCN-EDRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p126_ccn_edrng_algorithmic_drg_3_6_001]]

## Evidence
- Pages 126 to 126: CCN-EDRNG-ALGORITHMIC/DRG.3.6 Inputs Review I_VQ_DRNG to verify that: - The TOE provides backward secrecy on the granularity I_VQ_DRNG level of internal random numbers.
- Evidence notes: [[EV_p126_ccn_edrng_algorithmic_drg_3_6_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p126_ccn_edrng_algorithmic_drg_3_6_001]]
- `part_of` -> [[6.4.1.3.6_Backward_Secrecy|6.4.1.3.6 Backward Secrecy]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.10]]

## Incoming edges
- [[6.4.1.3.6_Backward_Secrecy|6.4.1.3.6 Backward Secrecy]] -> `has_test`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p126_ccn_edrng_algorithmic_drg_3_6_001]] -> `references`
- [[Table_51_Backward_Secrecy_Notes|Table 51. Backward Secrecy – Notes]] -> `summarizes`
- [[EDRNG.10]] -> `validated_by`
