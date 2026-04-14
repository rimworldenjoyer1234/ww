---
id: test-ccn-edrng-algorithmic-drg-3-3
title: CCN-EDRNG-ALGORITHMIC/DRG.3.3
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
  - 6.4.1.3.4 Effective Internal State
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

# CCN-EDRNG-ALGORITHMIC/DRG.3.3

## Procedural description
CCN-EDRNG-ALGORITHMIC/DRG.3.3 Inputs

Review I_VQ_DRNG to verify that: - The TOE has an effective internal state that comprises at least 246 bits. I_VQ_DRNG - The effective internal state of the TOE complies with the specific note listed in Table 49.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.4 Effective Internal State. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.4_Effective_Internal_State|6.4.1.3.4 Effective Internal State]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.08]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.3.4_Effective_Internal_State|6.4.1.3.4 Effective Internal State]], [[CCN-EDRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p125_ccn_edrng_algorithmic_drg_3_3_001]]

## Evidence
- Pages 125 to 125: CCN-EDRNG-ALGORITHMIC/DRG.3.3 Inputs Review I_VQ_DRNG to verify that: - The TOE has an effective internal state that comprises at least 246 bits. I_VQ_DRNG - The effective internal state of the TOE complies with the specific note listed in Table 49.
- Evidence notes: [[EV_p125_ccn_edrng_algorithmic_drg_3_3_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p125_ccn_edrng_algorithmic_drg_3_3_001]]
- `part_of` -> [[6.4.1.3.4_Effective_Internal_State|6.4.1.3.4 Effective Internal State]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.08]]

## Incoming edges
- [[6.4.1.3.4_Effective_Internal_State|6.4.1.3.4 Effective Internal State]] -> `has_test`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p125_ccn_edrng_algorithmic_drg_3_3_001]] -> `references`
- [[Table_49_Effective_Internal_State_Notes|Table 49. Effective Internal State – Notes]] -> `summarizes`
- [[EDRNG.08]] -> `validated_by`
