---
id: test-ccn-drng-algorithmic-drg-3-7
title: CCN-DRNG-ALGORITHMIC/DRG.3.7
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 113
page_end: 113
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.7 Enhanced Backward Secrecy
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

# CCN-DRNG-ALGORITHMIC/DRG.3.7

## Procedural description
CCN-DRNG-ALGORITHMIC/DRG.3.7 Inputs

Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE provides enhanced backward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table I_IMP_DRNG 40. Note: For the analysis of enhanced backward secrecy, the tester shall not only consider the formal model, but also the TOE implementation.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.7 Enhanced Backward Secrecy. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.11]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]], [[CCN-DRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p113_ccn_drng_algorithmic_drg_3_7_001]]

## Evidence
- Pages 113 to 113: CCN-DRNG-ALGORITHMIC/DRG.3.7 Inputs Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE provides enhanced backward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table I_IMP_DRNG 40. Note: For the analysis of enhanced backward secrecy, the tester shall not only consider the formal model, but also the TOE implementation.
- Evidence notes: [[EV_p113_ccn_drng_algorithmic_drg_3_7_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_84_Algorithmic_Properties.2|Note 84 [Algorithmic Properties.2]]]
- `constrained_by` -> [[Note_85_Attacker_Assumption.3|Note 85 [Attacker Assumption.3]]]
- `constrained_by` -> [[Note_86_One-way_function|Note 86 [One-way function]]]
- `evidenced_by` -> [[EV_p113_ccn_drng_algorithmic_drg_3_7_001]]
- `part_of` -> [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.11]]

## Incoming edges
- [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]] -> `has_test`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p113_ccn_drng_algorithmic_drg_3_7_001]] -> `references`
- [[Table_40_Enhanced_Backward_Secrecy_Notes|Table 40. Enhanced Backward Secrecy – Notes]] -> `summarizes`
- [[DRNG.11]] -> `validated_by`
