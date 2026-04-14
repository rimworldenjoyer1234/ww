---
id: note-21
title: "Note 21 [Analog Model Assumptions]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 48
page_end: 48
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.3 STOCHASTIC MODEL VALIDATION
  - 2.4.1.3.1 Stochastic Model Assumptions Validation
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Analog Model Assumptions
  - Note 21
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 21 [Analog Model Assumptions]

## Normative note
Note 21 [Analog Model Assumptions]

All assumptions underlying the analog Stochastic Model shall be experimentally validated. Examples, without loss of generality, include: - Properties of the process {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 (e.g., whether the variables are iid, the process is Markovian, is stationary, is q-dependent…), - Distributional assumptions (e.g., 𝑋𝑋𝑡𝑡 ∼ 𝒟𝒟 for a known 𝒟𝒟). For this purpose, appropriate statistical hypothesis testing techniques shall be employed.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.1 Stochastic Model Assumptions Validation.

## Relations
- Parent: [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]], [[CCN-PTRNG]], [[CCN-PTRNG-MODELVAL]], [[Table_7_Validation_of_Assumptions_Notes|Table 7. Validation of Assumptions – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p048_note_21_analog_model_assumptions_001]]

## Evidence
- Pages 48 to 48: Note 21 [Analog Model Assumptions] All assumptions underlying the analog Stochastic Model shall be experimentally validated. Examples, without loss of generality, include: - Properties of the process {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 (e.g., whether the variables are iid, the process is Markovian, is stationary, is q-dependent…), - Distributional assumptions (e.g., 𝑋𝑋𝑡𝑡 ∼ 𝒟𝒟 for a known 𝒟𝒟). For this purpose, appropriate statistical hypothesis testing techniques shall be employed.
- Evidence notes: [[EV_p048_note_21_analog_model_assumptions_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p048_note_21_analog_model_assumptions_001]]
- `part_of` -> [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]]

## Incoming edges
- [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]] -> `constrained_by`
- [[PTRNG.07]] -> `constrained_by`
- [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODELVAL]] -> `has_note`
- [[Table_7_Validation_of_Assumptions_Notes|Table 7. Validation of Assumptions – Notes]] -> `has_note`
- [[EV_p048_note_21_analog_model_assumptions_001]] -> `references`
