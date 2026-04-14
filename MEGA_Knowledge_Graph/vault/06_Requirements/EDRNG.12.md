---
id: req-edrng-12
title: EDRNG.12
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 127
page_end: 128
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.8 Additional Input
requirement_ids: []
task_ids: []
test_ids:
  - CCN-EDRNG-ALGORITHMIC/DRG.3.8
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

# EDRNG.12

## Normative text
- If additional input is permitted, the TOE shall [EDRNG.12] accept additional input that does not weaken the strength of the EDRNG even if an attacker is able to control the additional input, and comply with the specific note listed in the table below: Additional Input CCN Class Notes CCN-EDRNG Note 81

Table 53. Additional Input – Notes - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.8 Additional Input. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.8_Additional_Input|6.4.1.3.8 Additional Input]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.3.8_Additional_Input|6.4.1.3.8 Additional Input]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]]
- Standards: None recorded.
- Evidence: [[EV_p127_edrng_12_001]]

## Evidence
- Pages 127 to 128: - If additional input is permitted, the TOE shall [EDRNG.12] accept additional input that does not weaken the strength of the EDRNG even if an attacker is able to control the additional input, and comply with the specific note listed in the table below: Additional Input CCN Class Notes CCN-EDRNG Note 81 Table 53. Additional Input – Notes - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p127_edrng_12_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p127_edrng_12_001]]
- `part_of` -> [[6.4.1.3.8_Additional_Input|6.4.1.3.8 Additional Input]]
- `part_of` -> [[CCN-EDRNG-ALGORITHMIC]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]]

## Incoming edges
- [[6.4.1.3.8_Additional_Input|6.4.1.3.8 Additional Input]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p127_edrng_12_001]] -> `references`
- [[Table_53_Additional_Input_Notes|Table 53. Additional Input – Notes]] -> `summarizes`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]] -> `validates`
