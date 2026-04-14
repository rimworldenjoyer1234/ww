---
id: task-ccn-ptrng-modelval
title: CCN-PTRNG-MODELVAL
type: evaluation_task
source_document: MEGA
source_file: mega.pdf
page_start: 32
page_end: 32
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_task
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# CCN-PTRNG-MODELVAL

## Task description
CCN-PTRNG CCN-PTRNG-MODELVAL EVALUATION TASK

The tester shall validate, using I_VAL, that the stochastic model (I_SM) accurately reflects the behavior of the TOE’s noise source and supports a conservative and empirically justified min-entropy per raw random number bit bound across the entire admissible range of environmental conditions.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[CCN-PTRNG]]
- Children: [[Note_19_Validation_Conditions|Note 19 [Validation Conditions]]], [[Note_20_Pre-silicon_Design_Validation|Note 20 [Pre-silicon Design Validation]]], [[Note_21_Analog_Model_Assumptions|Note 21 [Analog Model Assumptions]]], [[Note_22_PTG.2.1_Validation|Note 22 [PTG.2.1 Validation]]], [[Note_23_Noise_Component_Separation|Note 23 [Noise Component Separation]]], [[Note_24_Estimation_Methods|Note 24 [Estimation Methods]]], [[Note_25_Real_Parameters|Note 25 [Real Parameters]]], [[Note_26_Prediction_Estimate|Note 26 [Prediction Estimate]]], [[PTRNG.07]], [[PTRNG.08]], [[PTRNG.09]], [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]], [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]], [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[CCN-PTRNG]]
- Tests: [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]], [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]], [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]]
- Standards: None recorded.
- Evidence: [[EV_p032_ccn_ptrng_modelval_001]]

## Evidence
- Pages 32 to 32: CCN-PTRNG CCN-PTRNG-MODELVAL EVALUATION TASK The tester shall validate, using I_VAL, that the stochastic model (I_SM) accurately reflects the behavior of the TOE’s noise source and supports a conservative and empirically justified min-entropy per raw random number bit bound across the entire admissible range of environmental conditions.
- Evidence notes: [[EV_p032_ccn_ptrng_modelval_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p032_ccn_ptrng_modelval_001]]
- `has_note` -> [[Note_19_Validation_Conditions|Note 19 [Validation Conditions]]]
- `has_note` -> [[Note_20_Pre-silicon_Design_Validation|Note 20 [Pre-silicon Design Validation]]]
- `has_note` -> [[Note_21_Analog_Model_Assumptions|Note 21 [Analog Model Assumptions]]]
- `has_note` -> [[Note_22_PTG.2.1_Validation|Note 22 [PTG.2.1 Validation]]]
- `has_note` -> [[Note_23_Noise_Component_Separation|Note 23 [Noise Component Separation]]]
- `has_note` -> [[Note_24_Estimation_Methods|Note 24 [Estimation Methods]]]
- `has_note` -> [[Note_25_Real_Parameters|Note 25 [Real Parameters]]]
- `has_note` -> [[Note_26_Prediction_Estimate|Note 26 [Prediction Estimate]]]
- `has_requirement` -> [[PTRNG.07]]
- `has_requirement` -> [[PTRNG.08]]
- `has_requirement` -> [[PTRNG.09]]
- `has_test` -> [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]]
- `has_test` -> [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]]
- `has_test` -> [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]]
- `part_of` -> [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]]

## Incoming edges
- [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-PTRNG]] -> `has_task`
- [[PTRNG.07]] -> `part_of`
- [[PTRNG.08]] -> `part_of`
- [[PTRNG.09]] -> `part_of`
- [[EV_p032_ccn_ptrng_modelval_001]] -> `references`
- [[Table_56_Summary_of_CCN-PTRNG_Evaluation_Tasks|Table 56. Summary of CCN-PTRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
