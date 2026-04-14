---
id: test-ccn-edrng-algorithmic-drg-3-5
title: CCN-EDRNG-ALGORITHMIC/DRG.3.5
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
  - 6.4.1.3.5 Forward Secrecy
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

# CCN-EDRNG-ALGORITHMIC/DRG.3.5

## Procedural description
CCN-EDRNG-ALGORITHMIC/DRG.3.5 Inputs

Review I_VQ_DRNG to verify that: - The TOE provides forward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 50.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.5 Forward Secrecy. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.5_Forward_Secrecy|6.4.1.3.5 Forward Secrecy]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.09]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.3.5_Forward_Secrecy|6.4.1.3.5 Forward Secrecy]], [[CCN-EDRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p126_ccn_edrng_algorithmic_drg_3_5_001]]

## Evidence
- Pages 126 to 126: CCN-EDRNG-ALGORITHMIC/DRG.3.5 Inputs Review I_VQ_DRNG to verify that: - The TOE provides forward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 50.
- Evidence notes: [[EV_p126_ccn_edrng_algorithmic_drg_3_5_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p126_ccn_edrng_algorithmic_drg_3_5_001]]
- `part_of` -> [[6.4.1.3.5_Forward_Secrecy|6.4.1.3.5 Forward Secrecy]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.09]]

## Incoming edges
- [[6.4.1.3.5_Forward_Secrecy|6.4.1.3.5 Forward Secrecy]] -> `has_test`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p126_ccn_edrng_algorithmic_drg_3_5_001]] -> `references`
- [[Table_50_Forward_Secrecy_Notes|Table 50. Forward Secrecy – Notes]] -> `summarizes`
- [[EDRNG.09]] -> `validated_by`
