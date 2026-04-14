---
id: note-19
title: "Note 19 [Validation Conditions]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 47
page_end: 48
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.3 STOCHASTIC MODEL VALIDATION
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 19
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 19 [Validation Conditions]

## Normative note
Note 19 [Validation Conditions]

The validation of the stochastic model shall consider the influence of the entire admissible range of environmental conditions on the behavior of the noise source and the stability of the model physical parameters. For this, empirical data collected across the entire admissible range of environmental conditions shall be used for the validation of the stochastic model. Thus, for the concrete operational environment: - The entire range of admissible environmental conditions shall be taken into account (e.g., temperature, supply voltage). Of course, sampling may be applied, but extreme conditions shall be considered. - Manufacturing process variations shall be addressed by analyzing multiple copies of the TOE. - System-level influences (e.g., surrounding circuitry) and aging effects may also be considered where relevant. Note 19 [Validation Conditions] The validation test plan shall cover all the above-mentioned requirements.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION.

## Relations
- Parent: [[2.4.1.3_STOCHASTIC_MODEL_VALIDATION|2.4.1.3 STOCHASTIC MODEL VALIDATION]], [[CCN-PTRNG-MODELVAL]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p047_note_19_validation_conditions_001]]

## Evidence
- Pages 47 to 48: Note 19 [Validation Conditions] The validation of the stochastic model shall consider the influence of the entire admissible range of environmental conditions on the behavior of the noise source and the stability of the model physical parameters. For this, empirical data collected across the entire admissible range of environmental conditions shall be used for the validation of the stochastic model. Thus, for the concrete operational environment: - The entire range of admissible environmental conditions shall be taken into account (e.g., temperature, supply voltage). Of course, sampling may...
- Evidence notes: [[EV_p047_note_19_validation_conditions_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p047_note_19_validation_conditions_001]]
- `part_of` -> [[2.4.1.3_STOCHASTIC_MODEL_VALIDATION|2.4.1.3 STOCHASTIC MODEL VALIDATION]]

## Incoming edges
- [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]] -> `constrained_by`
- [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]] -> `constrained_by`
- [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]] -> `constrained_by`
- [[2.4.1.3_STOCHASTIC_MODEL_VALIDATION|2.4.1.3 STOCHASTIC MODEL VALIDATION]] -> `has_note`
- [[CCN-PTRNG-MODELVAL]] -> `has_note`
- [[EV_p047_note_19_validation_conditions_001]] -> `references`
