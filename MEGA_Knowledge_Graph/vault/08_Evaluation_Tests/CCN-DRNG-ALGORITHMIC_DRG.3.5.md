---
id: test-ccn-drng-algorithmic-drg-3-5
title: CCN-DRNG-ALGORITHMIC/DRG.3.5
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 111
page_end: 111
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.5 Forward Secrecy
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

# CCN-DRNG-ALGORITHMIC/DRG.3.5

## Procedural description
CCN-DRNG-ALGORITHMIC/DRG.3.5 Inputs

Review I_VQ_DRNG to verify that: - The TOE provides forward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 38.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.5 Forward Secrecy. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.09]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]], [[CCN-DRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p111_ccn_drng_algorithmic_drg_3_5_001]]

## Evidence
- Pages 111 to 111: CCN-DRNG-ALGORITHMIC/DRG.3.5 Inputs Review I_VQ_DRNG to verify that: - The TOE provides forward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 38.
- Evidence notes: [[EV_p111_ccn_drng_algorithmic_drg_3_5_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_81_Algorithmic_Properties.1|Note 81 [Algorithmic Properties.1]]]
- `constrained_by` -> [[Note_82_Attacker_Assumption.2|Note 82 [Attacker Assumption.2]]]
- `constrained_by` -> [[Note_83_Security_Strength|Note 83 [Security Strength]]]
- `evidenced_by` -> [[EV_p111_ccn_drng_algorithmic_drg_3_5_001]]
- `part_of` -> [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.09]]

## Incoming edges
- [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]] -> `has_test`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p111_ccn_drng_algorithmic_drg_3_5_001]] -> `references`
- [[Table_38_Forward_Secrecy_Notes|Table 38. Forward Secrecy – Notes]] -> `summarizes`
- [[DRNG.09]] -> `validated_by`
