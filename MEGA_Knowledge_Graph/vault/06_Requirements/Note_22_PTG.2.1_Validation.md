---
id: note-22
title: "Note 22 [PTG.2.1 Validation]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 49
page_end: 49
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
  - Note 22
  - PTG.2.1 Validation
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 22 [PTG.2.1 Validation]

## Normative note
Note 22 [PTG.2.1 Validation]

The (time-local) stationarity property of the {𝑅𝑅𝑖𝑖 }𝑖𝑖∈𝑁𝑁 process shall be supported by empirical results. This shall be done by analyzing autocorrelation and autocovariance computed either from the raw random numbers themselves, or from realizations of the physical variables 𝑋𝑋𝑡𝑡 – provided that the raw random numbers inherit this property from the process {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 .

- The tester shall perform the following evaluation test:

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
- Evidence: [[EV_p049_note_22_ptg_2_1_validation_001]]

## Evidence
- Pages 49 to 49: Note 22 [PTG.2.1 Validation] The (time-local) stationarity property of the {𝑅𝑅𝑖𝑖 }𝑖𝑖∈𝑁𝑁 process shall be supported by empirical results. This shall be done by analyzing autocorrelation and autocovariance computed either from the raw random numbers themselves, or from realizations of the physical variables 𝑋𝑋𝑡𝑡 – provided that the raw random numbers inherit this property from the process {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 . - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p049_note_22_ptg_2_1_validation_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p049_note_22_ptg_2_1_validation_001]]
- `part_of` -> [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]]

## Incoming edges
- [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]] -> `constrained_by`
- [[PTRNG.07]] -> `constrained_by`
- [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODELVAL]] -> `has_note`
- [[Table_7_Validation_of_Assumptions_Notes|Table 7. Validation of Assumptions – Notes]] -> `has_note`
- [[EV_p049_note_22_ptg_2_1_validation_001]] -> `references`
