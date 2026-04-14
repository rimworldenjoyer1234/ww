---
id: req-edrng-10
title: EDRNG.10
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 126
page_end: 126
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.6 Backward Secrecy
requirement_ids: []
task_ids: []
test_ids:
  - CCN-EDRNG-ALGORITHMIC/DRG.3.6
note_ids: []
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# EDRNG.10

## Normative text
- The TOE shall [EDRNG.10] provide backward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below:

Backward Secrecy CCN Class Notes Note 81 CCN-EDRNG Note 82 Note 83

Table 51. Backward Secrecy – Notes - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.6 Backward Secrecy. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.6_Backward_Secrecy|6.4.1.3.6 Backward Secrecy]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.3.6_Backward_Secrecy|6.4.1.3.6 Backward Secrecy]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ALGORITHMIC_DRG.3.6|CCN-EDRNG-ALGORITHMIC/DRG.3.6]]
- Standards: None recorded.
- Evidence: [[EV_p126_edrng_10_001]]

## Evidence
- Pages 126 to 126: - The TOE shall [EDRNG.10] provide backward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below: Backward Secrecy CCN Class Notes Note 81 CCN-EDRNG Note 82 Note 83 Table 51. Backward Secrecy – Notes - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p126_edrng_10_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p126_edrng_10_001]]
- `part_of` -> [[6.4.1.3.6_Backward_Secrecy|6.4.1.3.6 Backward Secrecy]]
- `part_of` -> [[CCN-EDRNG-ALGORITHMIC]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_DRG.3.6|CCN-EDRNG-ALGORITHMIC/DRG.3.6]]

## Incoming edges
- [[6.4.1.3.6_Backward_Secrecy|6.4.1.3.6 Backward Secrecy]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p126_edrng_10_001]] -> `references`
- [[Table_51_Backward_Secrecy_Notes|Table 51. Backward Secrecy – Notes]] -> `summarizes`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.6|CCN-EDRNG-ALGORITHMIC/DRG.3.6]] -> `validates`
