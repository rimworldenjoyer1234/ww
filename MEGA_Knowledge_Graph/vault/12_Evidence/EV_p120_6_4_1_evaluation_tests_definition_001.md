---
id: evidence-section-6-4-1-evaluation-tests-definition
title: EV_p120_6_4_1_evaluation_tests_definition_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 120
page_end: 130
section_refs:
  - 6.4.1 EVALUATION TESTS DEFINITION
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
  - 6.4.1 EVALUATION TESTS DEFINITION
---

# EV_p120_6_4_1_evaluation_tests_definition_001

## Evidence text
6.4.1 EVALUATION TESTS DEFINITION

313. This subsection defines the specific evaluation tests for CCN-EDRNG generators, as established by CCN, which must be performed by the tester to complete the evaluation tasks in accordance with the specific CCN-EDRNG requirements.

6.4.1.1 EDRNG IMPLEMENTATION

314. This topic defines the evaluation tests required to fulfill the CCN-EDRNG- IMPLEMENTATION evaluation task. 315. An Enhanced Deterministic Random Number Generator (EDRNG) is, by design, an algorithmic construction that derives its security properties from the those of the cryptographic mechanisms it employs. As such, both its design and implementation must be understood and evaluated as cryptographic mechanisms. 316. For this reason, the design and implementation of TOEs belonging to the CCN- EDRNG functionality class (as in the case of the CCN-DRNG functionality class) shall be evaluated following the [CCN-MEMeC] methodology. Its use provides assurance that the TOE implementation corresponds to the declared design, that the cryptographic mechanisms employed and their parametrization are recommended according to [CCN-STIC-221] and that the associated CCN cryptographic requirements are enforced. This implies the secure management of the EDRNG´s internal state and the correct implementation of self-tests.

6.4.1.1.1 Cryptographic Evaluation - The TOE shall [EDRNG.01] be evaluated in accordance with the Cryptographic Mechanisms Evaluation Methodology ([CCN-MEMeC]) at evaluation level CL2 or CL3 and, in the context of this evaluation, comply with the specific note listed in the table below:

Cryptographic Evaluation CCN Class Notes CCN-EDRNG Note 70

Table 44. Cryptographic Evaluation – Notes - The tester shall perform the following evaluation test:

CCN-EDRNG-IMPLEMENTATION/MEMeC Inputs

Verify in, I_VQ_DRNG (or I_90A) that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology I_VQ_DRNG at level CL2 or CL3, considering the specific note listed in T

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6.4.1 EVALUATION TESTS DEFINITION. It supports [[6.4.1_EVALUATION_TESTS_DEFINITION|6.4.1 EVALUATION TESTS DEFINITION]].

## Relations
- Parent: [[6.4.1_EVALUATION_TESTS_DEFINITION|6.4.1 EVALUATION TESTS DEFINITION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[6.4.1_EVALUATION_TESTS_DEFINITION|6.4.1 EVALUATION TESTS DEFINITION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[6.4.1_EVALUATION_TESTS_DEFINITION|6.4.1 EVALUATION TESTS DEFINITION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[6.4.1_EVALUATION_TESTS_DEFINITION|6.4.1 EVALUATION TESTS DEFINITION]]

## Incoming edges
- [[6.4.1_EVALUATION_TESTS_DEFINITION|6.4.1 EVALUATION TESTS DEFINITION]] -> `evidenced_by`
- [[6.4.1_EVALUATION_TESTS_DEFINITION|6.4.1 EVALUATION TESTS DEFINITION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
