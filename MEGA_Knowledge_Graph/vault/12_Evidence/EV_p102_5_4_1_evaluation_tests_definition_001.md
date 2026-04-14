---
id: evidence-section-5-4-1-evaluation-tests-definition
title: EV_p102_5_4_1_evaluation_tests_definition_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 102
page_end: 115
section_refs:
  - 5.4.1 EVALUATION TESTS DEFINITION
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
  - 5.4.1 EVALUATION TESTS DEFINITION
---

# EV_p102_5_4_1_evaluation_tests_definition_001

## Evidence text
5.4.1 EVALUATION TESTS DEFINITION

287. This subsection defines the specific evaluation tests for Deterministic Random Number Generators, as established by CCN, which must be performed by the tester to complete the evaluation tasks in accordance with the specific CCN- DRNG requirements.

5.4.1.1 DRNG IMPLEMENTATION

288. This topic defines the evaluation tests required to fulfill the CCN-DRNG- IMPLEMENTATION evaluation task. 289. A Deterministic Random Number Generator (DRNG) is, by design, an algorithmic construction that derives its security properties from the those of the cryptographic mechanisms it employs. As such, both its design and implementation must be understood and evaluated as cryptographic mechanisms. 290. For this reason, the design and implementation of TOEs belonging to the CCN- DRNG functionality class shall be evaluated following the [CCN-MEMeC] methodology. Its use provides assurance that the TOE implementation corresponds to the declared design, that the cryptographic mechanisms employed and their parametrization are recommended according to [CCN-STIC- 221] and that the associated CCN cryptographic requirements are enforced. This implies the secure management of the DRNG´s internal state and the correct implementation of self-tests.

5.4.1.1.1 Cryptographic Evaluation - The TOE shall [DRNG.01] be evaluated in accordance with the Cryptographic Mechanisms Evaluation Methodology ([CCN-MEMeC]) at evaluation level CL2 or CL3 and, in the context of this evaluation, comply with the specific note listed in the table below:

Cryptographic Evaluation CCN Class Notes CCN-DRNG Note 70

Table 32. Cryptographic Evaluation – Notes Note 70 [Self-Tests]

As part of the CCN-SELFTEST evaluation task defined in the [CCN-MEMeC] methodology, the TOE shall execute the implemented self-tests prior to the output of any internal random number.

- The tester shall perform the following evaluation test:

CCN-DRNG-IMPLEMENTATION/MEMeC Inputs

Verify in, I_VQ_DRNG (or I_90A

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.4.1 EVALUATION TESTS DEFINITION. It supports [[5.4.1_EVALUATION_TESTS_DEFINITION|5.4.1 EVALUATION TESTS DEFINITION]].

## Relations
- Parent: [[5.4.1_EVALUATION_TESTS_DEFINITION|5.4.1 EVALUATION TESTS DEFINITION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.4.1_EVALUATION_TESTS_DEFINITION|5.4.1 EVALUATION TESTS DEFINITION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.4.1_EVALUATION_TESTS_DEFINITION|5.4.1 EVALUATION TESTS DEFINITION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.4.1_EVALUATION_TESTS_DEFINITION|5.4.1 EVALUATION TESTS DEFINITION]]

## Incoming edges
- [[5.4.1_EVALUATION_TESTS_DEFINITION|5.4.1 EVALUATION TESTS DEFINITION]] -> `evidenced_by`
- [[5.4.1_EVALUATION_TESTS_DEFINITION|5.4.1 EVALUATION TESTS DEFINITION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
