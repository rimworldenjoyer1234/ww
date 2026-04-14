---
id: evidence-test-ccn-hptrng-source-ptrng
title: EV_p072_ccn_hptrng_source_ptrng_001
type: evidence_chunk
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
  - CCN-HPTRNG-SOURCE/PTRNG
---

# EV_p072_ccn_hptrng_source_ptrng_001

## Evidence text
CCN-HPTRNG-SOURCE/PTRNG Inputs

Verify that the implemented internal PTRNG is compliant with the CCN-PTRNG functionality class. Both of the following options are valid for this verification: - Perform an evaluation in accordance with the present I_TDS methodology to verify compliance with the corresponding requirements of the CCN-PTRNG I_IMP functionality class. I_SM - Verify that the TOE incorporates an internal PTRNG I_VAL that has been previously certified as CCN-PTRNG. In this case, verify that the PTRNG has been configured in I_IRN accordance with the methods, parameters and I_HEALTH requirements established in its secure usage I_TEST procedures and user guidance documentation. In addition, verify, in the context of the evaluation of the inner PTRNG, that the TOE complies with the specific note listed in Table 19.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.2 ENTROPY SOURCE EVALUATION, 3.4.1.2.1 PTRNG Evaluation. It supports [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]].

## Relations
- Parent: [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]]

## Incoming edges
- [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]] -> `evidenced_by`
- [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
