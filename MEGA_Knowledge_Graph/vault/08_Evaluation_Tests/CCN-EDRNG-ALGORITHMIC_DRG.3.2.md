---
id: test-ccn-edrng-algorithmic-drg-3-2
title: CCN-EDRNG-ALGORITHMIC/DRG.3.2
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 125
page_end: 125
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.3 Request Length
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

# CCN-EDRNG-ALGORITHMIC/DRG.3.2

## Procedural description
CCN-EDRNG-ALGORITHMIC/DRG.3.2 Inputs

Review I_VQ_DRNG to verify that: - The TOE accepts requests that comprise a maximum length of 219 bits. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 48.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.3 Request Length. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.3_Request_Length|6.4.1.3.3 Request Length]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.07]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.3.3_Request_Length|6.4.1.3.3 Request Length]], [[CCN-EDRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p125_ccn_edrng_algorithmic_drg_3_2_001]]

## Evidence
- Pages 125 to 125: CCN-EDRNG-ALGORITHMIC/DRG.3.2 Inputs Review I_VQ_DRNG to verify that: - The TOE accepts requests that comprise a maximum length of 219 bits. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 48.
- Evidence notes: [[EV_p125_ccn_edrng_algorithmic_drg_3_2_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p125_ccn_edrng_algorithmic_drg_3_2_001]]
- `part_of` -> [[6.4.1.3.3_Request_Length|6.4.1.3.3 Request Length]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.07]]

## Incoming edges
- [[6.4.1.3.3_Request_Length|6.4.1.3.3 Request Length]] -> `has_test`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p125_ccn_edrng_algorithmic_drg_3_2_001]] -> `references`
- [[Table_48_Request_Length_Notes|Table 48. Request Length – Notes]] -> `summarizes`
- [[EDRNG.07]] -> `validated_by`
