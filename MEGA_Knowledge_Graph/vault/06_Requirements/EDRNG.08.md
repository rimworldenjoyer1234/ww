---
id: req-edrng-08
title: EDRNG.08
type: requirement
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
task_ids: []
test_ids:
  - CCN-EDRNG-ALGORITHMIC/DRG.3.3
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

# EDRNG.08

## Normative text
- The TOE shall [EDRNG.08] have an effective internal state that comprises at least 246 bits, and comply with the specific note listed in the table below:

Effective Internal State CCN Class Notes CCN-EDRNG Note 80

Table 49. Effective Internal State – Notes - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.4 Effective Internal State. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.4_Effective_Internal_State|6.4.1.3.4 Effective Internal State]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.3.4_Effective_Internal_State|6.4.1.3.4 Effective Internal State]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ALGORITHMIC_DRG.3.3|CCN-EDRNG-ALGORITHMIC/DRG.3.3]]
- Standards: None recorded.
- Evidence: [[EV_p125_edrng_08_001]]

## Evidence
- Pages 125 to 125: - The TOE shall [EDRNG.08] have an effective internal state that comprises at least 246 bits, and comply with the specific note listed in the table below: Effective Internal State CCN Class Notes CCN-EDRNG Note 80 Table 49. Effective Internal State – Notes - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p125_edrng_08_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p125_edrng_08_001]]
- `part_of` -> [[6.4.1.3.4_Effective_Internal_State|6.4.1.3.4 Effective Internal State]]
- `part_of` -> [[CCN-EDRNG-ALGORITHMIC]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_DRG.3.3|CCN-EDRNG-ALGORITHMIC/DRG.3.3]]

## Incoming edges
- [[6.4.1.3.4_Effective_Internal_State|6.4.1.3.4 Effective Internal State]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p125_edrng_08_001]] -> `references`
- [[Table_49_Effective_Internal_State_Notes|Table 49. Effective Internal State – Notes]] -> `summarizes`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.3|CCN-EDRNG-ALGORITHMIC/DRG.3.3]] -> `validates`
