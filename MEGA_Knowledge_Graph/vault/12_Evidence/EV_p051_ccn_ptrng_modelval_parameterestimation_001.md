---
id: evidence-test-ccn-ptrng-modelval-parameterestimation
title: EV_p051_ccn_ptrng_modelval_parameterestimation_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - CCN-PTRNG-MODELVAL/ParameterEstimation
---

# EV_p051_ccn_ptrng_modelval_parameterestimation_001

## Evidence text
CCN-PTRNG-MODELVAL/ParameterEstimation Inputs

Verify, using I_VAL that the physical parameters in I_SM have been experimentally estimated. To do so, the tester shall: 1. Verify, using I_VAL, that I_SM complies with the specific notes provided in Table 8. 2. Assess, using I_VAL, the reproducibility of the estimation process performed by the vendor. To this end, the tester I_SM shall: I_VAL a. Review the experimental and statistical procedures, tools, and data sets provided in I_VAL. b. Repeat at least one set of estimation procedures, using a representative sample of the procedures in I_VAL. If deemed necessary, perform additional validation checks using independent tools or methods employing the datasets provided in I_VAL.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.2 Physical Parameters Estimation. It supports [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]].

## Relations
- Parent: [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]]

## Incoming edges
- [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]] -> `evidenced_by`
- [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
