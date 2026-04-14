---
id: evidence-test-ccn-ptrng-modelval-assumptions
title: EV_p049_ccn_ptrng_modelval_assumptions_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - CCN-PTRNG-MODELVAL/Assumptions
---

# EV_p049_ccn_ptrng_modelval_assumptions_001

## Evidence text
CCN-PTRNG-MODELVAL/Assumptions Inputs

Verify, using I_VAL that the assumptions considered in I_SM are consistent with the design and the implementation of the noise source, and have been experimentally validated. To do so, the tester shall: 1. Verify, using I_VAL, that I_SM complies with the specific notes provided in Table 7. 2. Assess, using I_VAL, the reproducibility of the validation process performed by the vendor. To this end, the tester I_SM shall: I_VAL a. Review the statistical procedures, tools, and data sets provided in I_VAL. - Repeat at least one set of validation procedures, using a representative sample of the procedures in I_VAL. 3. If deemed necessary, perform additional validation checks using independent tools or methods employing the datasets provided in I_VAL.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.1 Stochastic Model Assumptions Validation. It supports [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]].

## Relations
- Parent: [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]]

## Incoming edges
- [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]] -> `evidenced_by`
- [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
