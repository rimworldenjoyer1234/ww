---
id: req-ptrng-07
title: PTRNG.07
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 48
page_end: 49
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.3 STOCHASTIC MODEL VALIDATION
  - 2.4.1.3.1 Stochastic Model Assumptions Validation
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-MODELVAL/Assumptions
note_ids:
  - Note 20
  - Note 21
  - Note 22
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

# PTRNG.07

## Normative text
- The TOE shall [PTRNG.07] base the design of its noise source on a stochastic model whose underlying assumptions have been experimentally validated, and the validation process shall comply with the following notes:

Validation of Assumptions CCN Class Notes Note 19 Note 20 CCN-PTRNG Note 21 Note 22

Table 7. Validation of Assumptions – Notes

Note 20 [Pre-silicon Design Validation]

The stochastic model selected or developed for the noise source shall have been considered during its design phase. Ideally, the model should exist prior to the concrete implementation of the entropy source, serving as a design guide. Evidence shall be provided showing how the stochastic model has guided deign decisions. A stochastic model developed retrospectively for an already implemented entropy source is strongly discouraged.

Note 21 [Analog Model Assumptions]

All assumptions underlying the analog Stochastic Model shall be experimentally validated. Examples, without loss of generality, include: - Properties of the process {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 (e.g., whether the variables are iid, the process is Markovian, is stationary, is q-dependent…), - Distributional assumptions (e.g., 𝑋𝑋𝑡𝑡 ∼ 𝒟𝒟 for a known 𝒟𝒟). For this purpose, appropriate statistical hypothesis testing techniques shall be employed. Note 22 [PTG.2.1 Validation]

The (time-local) stationarity property of the {𝑅𝑅𝑖𝑖 }𝑖𝑖∈𝑁𝑁 process shall be supported by empirical results. This shall be done by analyzing autocorrelation and autocovariance computed either from the raw random numbers themselves, or from realizations of the physical variables 𝑋𝑋𝑡𝑡 – provided that the raw random numbers inherit this property from the process {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 .

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.1 Stochastic Model Assumptions Validation. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]], [[CCN-PTRNG-MODELVAL]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]], [[CCN-PTRNG-MODELVAL]], [[CCN-PTRNG]], [[I_VAL]]
- Inputs: [[I_SM]], [[I_VAL]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]]
- Standards: None recorded.
- Evidence: [[EV_p048_ptrng_07_001]]

## Evidence
- Pages 48 to 49: - The TOE shall [PTRNG.07] base the design of its noise source on a stochastic model whose underlying assumptions have been experimentally validated, and the validation process shall comply with the following notes: Validation of Assumptions CCN Class Notes Note 19 Note 20 CCN-PTRNG Note 21 Note 22 Table 7. Validation of Assumptions – Notes Note 20 [Pre-silicon Design Validation] The stochastic model selected or developed for the noise source shall have been considered during its design phase. Ideally, the model should exist prior to the concrete implementation of the entropy source, servin...
- Evidence notes: [[EV_p048_ptrng_07_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_20_Pre-silicon_Design_Validation|Note 20 [Pre-silicon Design Validation]]]
- `constrained_by` -> [[Note_21_Analog_Model_Assumptions|Note 21 [Analog Model Assumptions]]]
- `constrained_by` -> [[Note_22_PTG.2.1_Validation|Note 22 [PTG.2.1 Validation]]]
- `evidenced_by` -> [[EV_p048_ptrng_07_001]]
- `part_of` -> [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]]
- `part_of` -> [[CCN-PTRNG-MODELVAL]]
- `requires_input` -> [[I_SM]]
- `requires_input` -> [[I_VAL]]
- `validated_by` -> [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]]

## Incoming edges
- [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-MODELVAL]] -> `has_requirement`
- [[EV_p048_ptrng_07_001]] -> `references`
- [[Table_7_Validation_of_Assumptions_Notes|Table 7. Validation of Assumptions – Notes]] -> `summarizes`
- [[I_VAL]] -> `supports`
- [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]] -> `validates`
