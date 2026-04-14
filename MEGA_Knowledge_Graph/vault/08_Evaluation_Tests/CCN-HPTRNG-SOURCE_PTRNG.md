---
id: test-ccn-hptrng-source-ptrng
title: CCN-HPTRNG-SOURCE/PTRNG
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 72
page_end: 72
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.2 ENTROPY SOURCE EVALUATION
  - 3.4.1.2.1 PTRNG Evaluation
requirement_ids: []
task_ids:
  - CCN-HPTRNG-SOURCE
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-HPTRNG
extraction_confidence: high
---

# CCN-HPTRNG-SOURCE/PTRNG

## Procedural description
CCN-HPTRNG-SOURCE/PTRNG Inputs

Verify that the implemented internal PTRNG is compliant with the CCN-PTRNG functionality class. Both of the following options are valid for this verification: - Perform an evaluation in accordance with the present I_TDS methodology to verify compliance with the corresponding requirements of the CCN-PTRNG I_IMP functionality class. I_SM - Verify that the TOE incorporates an internal PTRNG I_VAL that has been previously certified as CCN-PTRNG. In this case, verify that the PTRNG has been configured in I_IRN accordance with the methods, parameters and I_HEALTH requirements established in its secure usage I_TEST procedures and user guidance documentation. In addition, verify, in the context of the evaluation of the inner PTRNG, that the TOE complies with the specific note listed in Table 19.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.2 ENTROPY SOURCE EVALUATION, 3.4.1.2.1 PTRNG Evaluation. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[HPTRNG.02]]
- Inputs: [[I_HEALTH]], [[I_IMP]], [[I_IRN]], [[I_SM]], [[I_TDS]], [[I_TEST]], [[I_VAL]]
- Tasks: None recorded.
- Tests: [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]], [[CCN-HPTRNG-SOURCE]]
- Standards: None recorded.
- Evidence: [[EV_p072_ccn_hptrng_source_ptrng_001]]

## Evidence
- Pages 72 to 72: CCN-HPTRNG-SOURCE/PTRNG Inputs Verify that the implemented internal PTRNG is compliant with the CCN-PTRNG functionality class. Both of the following options are valid for this verification: - Perform an evaluation in accordance with the present I_TDS methodology to verify compliance with the corresponding requirements of the CCN-PTRNG I_IMP functionality class. I_SM - Verify that the TOE incorporates an internal PTRNG I_VAL that has been previously certified as CCN-PTRNG. In this case, verify that the PTRNG has been configured in I_IRN accordance with the methods, parameters and I_HEALTH re...
- Evidence notes: [[EV_p072_ccn_hptrng_source_ptrng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_48_Inner_PTRNG_Health|Note 48 [Inner PTRNG Health]]]
- `evidenced_by` -> [[EV_p072_ccn_hptrng_source_ptrng_001]]
- `part_of` -> [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]]
- `requires_input` -> [[I_HEALTH]]
- `requires_input` -> [[I_IMP]]
- `requires_input` -> [[I_IRN]]
- `requires_input` -> [[I_SM]]
- `requires_input` -> [[I_TDS]]
- `requires_input` -> [[I_TEST]]
- `requires_input` -> [[I_VAL]]
- `validates` -> [[HPTRNG.02]]

## Incoming edges
- [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]] -> `has_test`
- [[CCN-HPTRNG-SOURCE]] -> `has_test`
- [[EV_p072_ccn_hptrng_source_ptrng_001]] -> `references`
- [[Table_19_PTRNG_Evaluation_Notes|Table 19. PTRNG Evaluation – Notes]] -> `summarizes`
- [[HPTRNG.02]] -> `validated_by`
