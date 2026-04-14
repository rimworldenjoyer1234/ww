---
id: task-ccn-ptrng-model
title: CCN-PTRNG-MODEL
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

# CCN-PTRNG-MODEL

## Task description
CCN-PTRNG CCN-PTRNG-MODEL EVALUATION TASK

The tester shall review the stochastic model of the noise source (I_SM), and verify that it is mathematically sound, physically grounded, and provides a justified estimation method for the min-entropy per raw random number bit.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[CCN-PTRNG]]
- Children: [[Note_10_Assumptions|Note 10 [Assumptions]]], [[Note_11_Digitization_Function|Note 11 [Digitization Function]]], [[Note_12_Digital_Stochastic_Model_Definition|Note 12 [Digital Stochastic Model Definition]]], [[Note_13_Auxiliary_Processes|Note 13 [Auxiliary Processes]]], [[Note_14_Avoiding_Post-Processing|Note 14 [Avoiding Post-Processing]]], [[Note_15_PTG.2.1|Note 15 [PTG.2.1]]], [[Note_16_Entropy_Bound_Formulation|Note 16 [Entropy Bound Formulation]]], [[Note_17_Entropy_Bound_Computation|Note 17 [Entropy Bound Computation]]], [[Note_18_Good_Parameters|Note 18 [Good Parameters]]], [[Note_07_Physical_Phenomenon|Note 7 [Physical Phenomenon]]], [[Note_08_Deterministic_Noise|Note 8 [Deterministic Noise]]], [[Note_09_Analog_Stochastic_Model_Definition|Note 9 [Analog Stochastic Model Definition]]], [[PTRNG.03]], [[PTRNG.04]], [[PTRNG.05]], [[PTRNG.06]], [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]], [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]], [[CCN-PTRNG-MODEL_ModelEntropy|CCN-PTRNG-MODEL/ModelEntropy]], [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[CCN-PTRNG]]
- Tests: [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]], [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]], [[CCN-PTRNG-MODEL_ModelEntropy|CCN-PTRNG-MODEL/ModelEntropy]], [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]]
- Standards: None recorded.
- Evidence: [[EV_p032_ccn_ptrng_model_001]]

## Evidence
- Pages 32 to 32: CCN-PTRNG CCN-PTRNG-MODEL EVALUATION TASK The tester shall review the stochastic model of the noise source (I_SM), and verify that it is mathematically sound, physically grounded, and provides a justified estimation method for the min-entropy per raw random number bit.
- Evidence notes: [[EV_p032_ccn_ptrng_model_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p032_ccn_ptrng_model_001]]
- `has_note` -> [[Note_10_Assumptions|Note 10 [Assumptions]]]
- `has_note` -> [[Note_11_Digitization_Function|Note 11 [Digitization Function]]]
- `has_note` -> [[Note_12_Digital_Stochastic_Model_Definition|Note 12 [Digital Stochastic Model Definition]]]
- `has_note` -> [[Note_13_Auxiliary_Processes|Note 13 [Auxiliary Processes]]]
- `has_note` -> [[Note_14_Avoiding_Post-Processing|Note 14 [Avoiding Post-Processing]]]
- `has_note` -> [[Note_15_PTG.2.1|Note 15 [PTG.2.1]]]
- `has_note` -> [[Note_16_Entropy_Bound_Formulation|Note 16 [Entropy Bound Formulation]]]
- `has_note` -> [[Note_17_Entropy_Bound_Computation|Note 17 [Entropy Bound Computation]]]
- `has_note` -> [[Note_18_Good_Parameters|Note 18 [Good Parameters]]]
- `has_note` -> [[Note_07_Physical_Phenomenon|Note 7 [Physical Phenomenon]]]
- `has_note` -> [[Note_08_Deterministic_Noise|Note 8 [Deterministic Noise]]]
- `has_note` -> [[Note_09_Analog_Stochastic_Model_Definition|Note 9 [Analog Stochastic Model Definition]]]
- `has_requirement` -> [[PTRNG.03]]
- `has_requirement` -> [[PTRNG.04]]
- `has_requirement` -> [[PTRNG.05]]
- `has_requirement` -> [[PTRNG.06]]
- `has_test` -> [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]]
- `has_test` -> [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]]
- `has_test` -> [[CCN-PTRNG-MODEL_ModelEntropy|CCN-PTRNG-MODEL/ModelEntropy]]
- `has_test` -> [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]]
- `part_of` -> [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]]

## Incoming edges
- [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-PTRNG]] -> `has_task`
- [[PTRNG.03]] -> `part_of`
- [[PTRNG.04]] -> `part_of`
- [[PTRNG.05]] -> `part_of`
- [[PTRNG.06]] -> `part_of`
- [[EV_p032_ccn_ptrng_model_001]] -> `references`
- [[Table_56_Summary_of_CCN-PTRNG_Evaluation_Tasks|Table 56. Summary of CCN-PTRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
