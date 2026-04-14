---
id: req-drng-10
title: DRNG.10
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 111
page_end: 111
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.6 Backward Secrecy
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-ALGORITHMIC/DRG.3.6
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

# DRNG.10

## Normative text
- The TOE shall [DRNG.10] provide backward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below:

Backward Secrecy CCN Class Notes Note 81 CCN-DRNG Note 82 Note 83 Table 39. Backward Secrecy – Notes - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.6 Backward Secrecy. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.6_Backward_Secrecy|5.4.1.3.6 Backward Secrecy]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.3.6_Backward_Secrecy|5.4.1.3.6 Backward Secrecy]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ALGORITHMIC_DRG.3.6|CCN-DRNG-ALGORITHMIC/DRG.3.6]]
- Standards: None recorded.
- Evidence: [[EV_p111_drng_10_001]]

## Evidence
- Pages 111 to 111: - The TOE shall [DRNG.10] provide backward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below: Backward Secrecy CCN Class Notes Note 81 CCN-DRNG Note 82 Note 83 Table 39. Backward Secrecy – Notes - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p111_drng_10_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p111_drng_10_001]]
- `part_of` -> [[5.4.1.3.6_Backward_Secrecy|5.4.1.3.6 Backward Secrecy]]
- `part_of` -> [[CCN-DRNG-ALGORITHMIC]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.6|CCN-DRNG-ALGORITHMIC/DRG.3.6]]

## Incoming edges
- [[5.4.1.3.6_Backward_Secrecy|5.4.1.3.6 Backward Secrecy]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p111_drng_10_001]] -> `references`
- [[Table_39_Backward_Secrecy_Notes|Table 39. Backward Secrecy – Notes]] -> `summarizes`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.6|CCN-DRNG-ALGORITHMIC/DRG.3.6]] -> `validates`
