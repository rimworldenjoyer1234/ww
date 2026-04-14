---
id: evidence-test-ccn-ptrng-modelval-entropyvalidation
title: EV_p052_ccn_ptrng_modelval_entropyvalidation_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 52
page_end: 52
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.3 STOCHASTIC MODEL VALIDATION
  - 2.4.1.3.3 Modeled Entropy Claim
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
  - CCN-PTRNG-MODELVAL/EntropyValidation
---

# EV_p052_ccn_ptrng_modelval_entropyvalidation_001

## Evidence text
CCN-PTRNG-MODELVAL/EntropyValidation Inputs

Verify, using I_VAL, that: - The min-entropy per raw random number bit lower bound 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , has been derived for the entire admissible range of environmental conditions. - The TOE complies with the specific notes listed in Table 9. I_VAL In order to do so, the tester shall review and repeat the method 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 employed by the vendor to validate ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . The tester may apply extra min-entropy predictor-based estimators.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.3 Modeled Entropy Claim. It supports [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]].

## Relations
- Parent: [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]]

## Incoming edges
- [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]] -> `evidenced_by`
- [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
