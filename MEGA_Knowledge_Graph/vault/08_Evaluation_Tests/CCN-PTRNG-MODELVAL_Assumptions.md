---
id: test-ccn-ptrng-modelval-assumptions
title: CCN-PTRNG-MODELVAL/Assumptions
type: evaluation_test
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

# CCN-PTRNG-MODELVAL/Assumptions

## Procedural description
CCN-PTRNG-MODELVAL/Assumptions Inputs

Verify, using I_VAL that the assumptions considered in I_SM are consistent with the design and the implementation of the noise source, and have been experimentally validated. To do so, the tester shall: 1. Verify, using I_VAL, that I_SM complies with the specific notes provided in Table 7. 2. Assess, using I_VAL, the reproducibility of the validation process performed by the vendor. To this end, the tester I_SM shall: I_VAL a. Review the statistical procedures, tools, and data sets provided in I_VAL. - Repeat at least one set of validation procedures, using a representative sample of the procedures in I_VAL. 3. If deemed necessary, perform additional validation checks using independent tools or methods employing the datasets provided in I_VAL.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.1 Stochastic Model Assumptions Validation. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.07]]
- Inputs: [[I_SM]], [[I_VAL]]
- Tasks: None recorded.
- Tests: [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]], [[CCN-PTRNG-MODELVAL]]
- Standards: None recorded.
- Evidence: [[EV_p049_ccn_ptrng_modelval_assumptions_001]]

## Evidence
- Pages 49 to 49: CCN-PTRNG-MODELVAL/Assumptions Inputs Verify, using I_VAL that the assumptions considered in I_SM are consistent with the design and the implementation of the noise source, and have been experimentally validated. To do so, the tester shall: 1. Verify, using I_VAL, that I_SM complies with the specific notes provided in Table 7. 2. Assess, using I_VAL, the reproducibility of the validation process performed by the vendor. To this end, the tester I_SM shall: I_VAL a. Review the statistical procedures, tools, and data sets provided in I_VAL. - Repeat at least one set of validation procedures, u...
- Evidence notes: [[EV_p049_ccn_ptrng_modelval_assumptions_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_19_Validation_Conditions|Note 19 [Validation Conditions]]]
- `constrained_by` -> [[Note_20_Pre-silicon_Design_Validation|Note 20 [Pre-silicon Design Validation]]]
- `constrained_by` -> [[Note_21_Analog_Model_Assumptions|Note 21 [Analog Model Assumptions]]]
- `constrained_by` -> [[Note_22_PTG.2.1_Validation|Note 22 [PTG.2.1 Validation]]]
- `evidenced_by` -> [[EV_p049_ccn_ptrng_modelval_assumptions_001]]
- `part_of` -> [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]]
- `requires_input` -> [[I_SM]]
- `requires_input` -> [[I_VAL]]
- `validates` -> [[PTRNG.07]]

## Incoming edges
- [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]] -> `has_test`
- [[CCN-PTRNG-MODELVAL]] -> `has_test`
- [[EV_p049_ccn_ptrng_modelval_assumptions_001]] -> `references`
- [[Table_7_Validation_of_Assumptions_Notes|Table 7. Validation of Assumptions – Notes]] -> `summarizes`
- [[PTRNG.07]] -> `validated_by`
