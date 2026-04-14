---
id: test-ccn-drng-algorithmic-drg-3-2
title: CCN-DRNG-ALGORITHMIC/DRG.3.2
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 109
page_end: 109
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.3 Request Length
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

# CCN-DRNG-ALGORITHMIC/DRG.3.2

## Procedural description
CCN-DRNG-ALGORITHMIC/DRG.3.2 Inputs

Review I_VQ_DRNG to verify that: - The TOE accepts requests that comprise a maximum length of 219 bits. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 36.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.3 Request Length. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.07]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]], [[CCN-DRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p109_ccn_drng_algorithmic_drg_3_2_001]]

## Evidence
- Pages 109 to 109: CCN-DRNG-ALGORITHMIC/DRG.3.2 Inputs Review I_VQ_DRNG to verify that: - The TOE accepts requests that comprise a maximum length of 219 bits. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 36.
- Evidence notes: [[EV_p109_ccn_drng_algorithmic_drg_3_2_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_78_Request_Counter|Note 78 [Request Counter]]]
- `constrained_by` -> [[Note_79_Zeroize_Non-Output_Bits|Note 79 [Zeroize Non-Output Bits]]]
- `evidenced_by` -> [[EV_p109_ccn_drng_algorithmic_drg_3_2_001]]
- `part_of` -> [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.07]]

## Incoming edges
- [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]] -> `has_test`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p109_ccn_drng_algorithmic_drg_3_2_001]] -> `references`
- [[Table_36_Request_Length_Notes|Table 36. Request Length – Notes]] -> `summarizes`
- [[DRNG.07]] -> `validated_by`
