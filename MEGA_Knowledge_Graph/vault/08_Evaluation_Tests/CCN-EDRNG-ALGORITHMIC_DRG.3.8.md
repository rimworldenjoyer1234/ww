---
id: test-ccn-edrng-algorithmic-drg-3-8
title: CCN-EDRNG-ALGORITHMIC/DRG.3.8
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 128
page_end: 128
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.8 Additional Input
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

# CCN-EDRNG-ALGORITHMIC/DRG.3.8

## Procedural description
CCN-EDRNG-ALGORITHMIC/DRG.3.8 Inputs

Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE accepts additional input that does not weaken I_VQ_DRNG the strength of the EDRNG even if an attacker is able I_IMP_DRNG to control the additional input. - The TOE complies with the specific note listed in Table 53.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.8 Additional Input. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.8_Additional_Input|6.4.1.3.8 Additional Input]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.12]], [[EDRNG.13]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.3.8_Additional_Input|6.4.1.3.8 Additional Input]], [[CCN-EDRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p128_ccn_edrng_algorithmic_drg_3_8_001]]

## Evidence
- Pages 128 to 128: CCN-EDRNG-ALGORITHMIC/DRG.3.8 Inputs Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE accepts additional input that does not weaken I_VQ_DRNG the strength of the EDRNG even if an attacker is able I_IMP_DRNG to control the additional input. - The TOE complies with the specific note listed in Table 53.
- Evidence notes: [[EV_p128_ccn_edrng_algorithmic_drg_3_8_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p128_ccn_edrng_algorithmic_drg_3_8_001]]
- `part_of` -> [[6.4.1.3.8_Additional_Input|6.4.1.3.8 Additional Input]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.12]]
- `validates` -> [[EDRNG.13]]

## Incoming edges
- [[6.4.1.3.8_Additional_Input|6.4.1.3.8 Additional Input]] -> `has_test`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p128_ccn_edrng_algorithmic_drg_3_8_001]] -> `references`
- [[Table_53_Additional_Input_Notes|Table 53. Additional Input – Notes]] -> `summarizes`
- [[EDRNG.12]] -> `validated_by`
- [[EDRNG.13]] -> `validated_by`
