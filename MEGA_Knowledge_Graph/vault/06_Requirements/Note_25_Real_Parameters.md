---
id: note-25
title: "Note 25 [Real Parameters]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 51
page_end: 51
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.3 STOCHASTIC MODEL VALIDATION
  - 2.4.1.3.2 Physical Parameters Estimation
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 25
  - Real Parameters
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 25 [Real Parameters]

## Normative note
Note 25 [Real Parameters]

Based on the employed parameter estimation procedures, the set 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 shall be established as the subset of 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 containing the physical parameter values that are expected to occur when the TOE is in operation across the entire admissible range of environmental conditions. It shall be verified that 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 ⊆ 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 . In particular, the boundary between 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 and 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 shall be identified and it shall be demonstrated that no values within 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 fall outside 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 . Note: Design parameters, which are fixed, shall also be considered.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.2 Physical Parameters Estimation.

## Relations
- Parent: [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]], [[CCN-PTRNG]], [[CCN-PTRNG-MODELVAL]], [[Table_8_Parameter_Estimation_Notes|Table 8. Parameter Estimation – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p051_note_25_real_parameters_001]]

## Evidence
- Pages 51 to 51: Note 25 [Real Parameters] Based on the employed parameter estimation procedures, the set 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 shall be established as the subset of 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 containing the physical parameter values that are expected to occur when the TOE is in operation across the entire admissible range of environmental conditions. It shall be verified that 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 ⊆ 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 . In particular, the boundary between 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 and 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 shall be identified and it shall be demonstrated that no values within 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 fall outside 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 . Note: Design parameters, which are fixed, shall also be considere...
- Evidence notes: [[EV_p051_note_25_real_parameters_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p051_note_25_real_parameters_001]]
- `part_of` -> [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]]

## Incoming edges
- [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]] -> `constrained_by`
- [[PTRNG.08]] -> `constrained_by`
- [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODELVAL]] -> `has_note`
- [[Table_8_Parameter_Estimation_Notes|Table 8. Parameter Estimation – Notes]] -> `has_note`
- [[EV_p051_note_25_real_parameters_001]] -> `references`
