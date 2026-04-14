---
id: test-ccn-ptrng-modelval-parameterestimation
title: CCN-PTRNG-MODELVAL/ParameterEstimation
type: evaluation_test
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
task_ids:
  - CCN-PTRNG-MODELVAL
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# CCN-PTRNG-MODELVAL/ParameterEstimation

## Procedural description
CCN-PTRNG-MODELVAL/ParameterEstimation Inputs

Verify, using I_VAL that the physical parameters in I_SM have been experimentally estimated. To do so, the tester shall: 1. Verify, using I_VAL, that I_SM complies with the specific notes provided in Table 8. 2. Assess, using I_VAL, the reproducibility of the estimation process performed by the vendor. To this end, the tester I_SM shall: I_VAL a. Review the experimental and statistical procedures, tools, and data sets provided in I_VAL. b. Repeat at least one set of estimation procedures, using a representative sample of the procedures in I_VAL. If deemed necessary, perform additional validation checks using independent tools or methods employing the datasets provided in I_VAL.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.2 Physical Parameters Estimation. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.08]]
- Inputs: [[I_SM]], [[I_VAL]]
- Tasks: None recorded.
- Tests: [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]], [[CCN-PTRNG-MODELVAL]]
- Standards: None recorded.
- Evidence: [[EV_p051_ccn_ptrng_modelval_parameterestimation_001]]

## Evidence
- Pages 51 to 51: CCN-PTRNG-MODELVAL/ParameterEstimation Inputs Verify, using I_VAL that the physical parameters in I_SM have been experimentally estimated. To do so, the tester shall: 1. Verify, using I_VAL, that I_SM complies with the specific notes provided in Table 8. 2. Assess, using I_VAL, the reproducibility of the estimation process performed by the vendor. To this end, the tester I_SM shall: I_VAL a. Review the experimental and statistical procedures, tools, and data sets provided in I_VAL. b. Repeat at least one set of estimation procedures, using a representative sample of the procedures in I_VAL....
- Evidence notes: [[EV_p051_ccn_ptrng_modelval_parameterestimation_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_19_Validation_Conditions|Note 19 [Validation Conditions]]]
- `constrained_by` -> [[Note_23_Noise_Component_Separation|Note 23 [Noise Component Separation]]]
- `constrained_by` -> [[Note_24_Estimation_Methods|Note 24 [Estimation Methods]]]
- `constrained_by` -> [[Note_25_Real_Parameters|Note 25 [Real Parameters]]]
- `evidenced_by` -> [[EV_p051_ccn_ptrng_modelval_parameterestimation_001]]
- `part_of` -> [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]]
- `requires_input` -> [[I_SM]]
- `requires_input` -> [[I_VAL]]
- `validates` -> [[PTRNG.08]]

## Incoming edges
- [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]] -> `has_test`
- [[CCN-PTRNG-MODELVAL]] -> `has_test`
- [[EV_p051_ccn_ptrng_modelval_parameterestimation_001]] -> `references`
- [[Table_8_Parameter_Estimation_Notes|Table 8. Parameter Estimation – Notes]] -> `summarizes`
- [[PTRNG.08]] -> `validated_by`
