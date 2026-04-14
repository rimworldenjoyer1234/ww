---
id: test-ccn-edrng-algorithmic-drg-3-7
title: CCN-EDRNG-ALGORITHMIC/DRG.3.7
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 127
page_end: 127
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.7 Enhanced Backward Secrecy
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

# CCN-EDRNG-ALGORITHMIC/DRG.3.7

## Procedural description
CCN-EDRNG-ALGORITHMIC/DRG.3.7 Inputs

Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE provides enhanced backward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table I_IMP_DRNG 52. Note: For the analysis of enhanced backward secrecy, the tester shall not only consider the formal model, but also the TOE implementation.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.7 Enhanced Backward Secrecy. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.7_Enhanced_Backward_Secrecy|6.4.1.3.7 Enhanced Backward Secrecy]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.11]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.3.7_Enhanced_Backward_Secrecy|6.4.1.3.7 Enhanced Backward Secrecy]], [[CCN-EDRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p127_ccn_edrng_algorithmic_drg_3_7_001]]

## Evidence
- Pages 127 to 127: CCN-EDRNG-ALGORITHMIC/DRG.3.7 Inputs Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE provides enhanced backward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table I_IMP_DRNG 52. Note: For the analysis of enhanced backward secrecy, the tester shall not only consider the formal model, but also the TOE implementation.
- Evidence notes: [[EV_p127_ccn_edrng_algorithmic_drg_3_7_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p127_ccn_edrng_algorithmic_drg_3_7_001]]
- `part_of` -> [[6.4.1.3.7_Enhanced_Backward_Secrecy|6.4.1.3.7 Enhanced Backward Secrecy]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.11]]

## Incoming edges
- [[6.4.1.3.7_Enhanced_Backward_Secrecy|6.4.1.3.7 Enhanced Backward Secrecy]] -> `has_test`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p127_ccn_edrng_algorithmic_drg_3_7_001]] -> `references`
- [[Table_52_Enhanced_Backward_Secrecy_Notes|Table 52. Enhanced Backward Secrecy – Notes]] -> `summarizes`
- [[EDRNG.11]] -> `validated_by`
