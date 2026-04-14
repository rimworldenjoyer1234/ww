---
id: req-drng-12
title: DRNG.12
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 113
page_end: 114
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.8 Additional Input
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-ALGORITHMIC/DRG.3.8
note_ids: []
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-DRNG
extraction_confidence: high
---

# DRNG.12

## Normative text
- If additional input is permitted, the TOE shall [DRNG.12] accept additional input that does not weaken the strength of the DRNG even if an attacker is able to control the additional input, and comply with the specific note listed in the table below:

Additional Input CCN Class Notes CCN-DRNG Note 81 Table 41. Additional Input – Notes - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.8 Additional Input. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]], [[I_IMP_DRNG]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]]
- Standards: None recorded.
- Evidence: [[EV_p113_drng_12_001]]

## Evidence
- Pages 113 to 114: - If additional input is permitted, the TOE shall [DRNG.12] accept additional input that does not weaken the strength of the DRNG even if an attacker is able to control the additional input, and comply with the specific note listed in the table below: Additional Input CCN Class Notes CCN-DRNG Note 81 Table 41. Additional Input – Notes - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p113_drng_12_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p113_drng_12_001]]
- `part_of` -> [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]]
- `part_of` -> [[CCN-DRNG-ALGORITHMIC]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]]

## Incoming edges
- [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p113_drng_12_001]] -> `references`
- [[Table_41_Additional_Input_Notes|Table 41. Additional Input – Notes]] -> `summarizes`
- [[I_IMP_DRNG]] -> `supports`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]] -> `validates`
