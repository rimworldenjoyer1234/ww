---
id: test-ccn-drng-algorithmic-drg-3-8
title: CCN-DRNG-ALGORITHMIC/DRG.3.8
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 114
page_end: 114
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.8 Additional Input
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

# CCN-DRNG-ALGORITHMIC/DRG.3.8

## Procedural description
CCN-DRNG-ALGORITHMIC/DRG.3.8 Inputs

Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE accepts additional input that does not weaken I_VQ_DRNG the strength of the DRNG even if an attacker is able to I_IMP_DRNG control the additional input. - The TOE complies with the specific note listed in Table 41.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.8 Additional Input. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.12]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]], [[CCN-DRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p114_ccn_drng_algorithmic_drg_3_8_001]]

## Evidence
- Pages 114 to 114: CCN-DRNG-ALGORITHMIC/DRG.3.8 Inputs Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE accepts additional input that does not weaken I_VQ_DRNG the strength of the DRNG even if an attacker is able to I_IMP_DRNG control the additional input. - The TOE complies with the specific note listed in Table 41.
- Evidence notes: [[EV_p114_ccn_drng_algorithmic_drg_3_8_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p114_ccn_drng_algorithmic_drg_3_8_001]]
- `part_of` -> [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.12]]

## Incoming edges
- [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]] -> `has_test`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p114_ccn_drng_algorithmic_drg_3_8_001]] -> `references`
- [[Table_41_Additional_Input_Notes|Table 41. Additional Input – Notes]] -> `summarizes`
- [[DRNG.12]] -> `validated_by`
