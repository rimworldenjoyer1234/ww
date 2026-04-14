---
id: test-ccn-drng-algorithmic-drg-3-3
title: CCN-DRNG-ALGORITHMIC/DRG.3.3
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 110
page_end: 110
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.4 Effective Internal State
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

# CCN-DRNG-ALGORITHMIC/DRG.3.3

## Procedural description
CCN-DRNG-ALGORITHMIC/DRG.3.3 Inputs

Review I_VQ_DRNG to verify that: - The TOE has an effective internal state that comprises at least 246 bits. I_VQ_DRNG - The effective internal state of the TOE complies with the specific note listed in Table 37.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.4 Effective Internal State. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.08]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]], [[CCN-DRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p110_ccn_drng_algorithmic_drg_3_3_001]]

## Evidence
- Pages 110 to 110: CCN-DRNG-ALGORITHMIC/DRG.3.3 Inputs Review I_VQ_DRNG to verify that: - The TOE has an effective internal state that comprises at least 246 bits. I_VQ_DRNG - The effective internal state of the TOE complies with the specific note listed in Table 37.
- Evidence notes: [[EV_p110_ccn_drng_algorithmic_drg_3_3_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_80_Attacker_Assumption.1|Note 80 [Attacker Assumption.1]]]
- `evidenced_by` -> [[EV_p110_ccn_drng_algorithmic_drg_3_3_001]]
- `part_of` -> [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.08]]

## Incoming edges
- [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]] -> `has_test`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p110_ccn_drng_algorithmic_drg_3_3_001]] -> `references`
- [[Table_37_Effective_Internal_State_Notes|Table 37. Effective Internal State – Notes]] -> `summarizes`
- [[DRNG.08]] -> `validated_by`
