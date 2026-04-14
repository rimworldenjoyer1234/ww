---
id: req-ptrng-11
title: PTRNG.11
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 55
page_end: 55
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.4 POST-PROCESSING EVALUATION
  - 2.4.1.4.2 Post-Processing Conformity
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-CONDITIONING/Conformity
note_ids: []
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# PTRNG.11

## Normative text
- The TOE shall [PTRNG.11] implement the post-processing function in a faithful and verifiable manner, corresponding to the declared design. - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.4 POST-PROCESSING EVALUATION, 2.4.1.4.2 Post-Processing Conformity. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.4.2_Post-Processing_Conformity|2.4.1.4.2 Post-Processing Conformity]], [[CCN-PTRNG-CONDITIONING]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.4.2_Post-Processing_Conformity|2.4.1.4.2 Post-Processing Conformity]], [[CCN-PTRNG-CONDITIONING]], [[CCN-PTRNG]], [[I_IRN]]
- Inputs: [[I_IMP]], [[I_IRN]], [[I_TDS]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]]
- Standards: None recorded.
- Evidence: [[EV_p055_ptrng_11_001]]

## Evidence
- Pages 55 to 55: - The TOE shall [PTRNG.11] implement the post-processing function in a faithful and verifiable manner, corresponding to the declared design. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p055_ptrng_11_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p055_ptrng_11_001]]
- `part_of` -> [[2.4.1.4.2_Post-Processing_Conformity|2.4.1.4.2 Post-Processing Conformity]]
- `part_of` -> [[CCN-PTRNG-CONDITIONING]]
- `requires_input` -> [[I_IMP]]
- `requires_input` -> [[I_IRN]]
- `requires_input` -> [[I_TDS]]
- `validated_by` -> [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]]

## Incoming edges
- [[2.4.1.4.2_Post-Processing_Conformity|2.4.1.4.2 Post-Processing Conformity]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-CONDITIONING]] -> `has_requirement`
- [[EV_p055_ptrng_11_001]] -> `references`
- [[I_IRN]] -> `supports`
- [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]] -> `validates`
