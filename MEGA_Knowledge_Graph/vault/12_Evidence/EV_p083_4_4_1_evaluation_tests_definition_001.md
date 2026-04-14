---
id: evidence-section-4-4-1-evaluation-tests-definition
title: EV_p083_4_4_1_evaluation_tests_definition_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 83
page_end: 96
section_refs:
  - 4.4.1 EVALUATION TESTS DEFINITION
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
  - 4.4.1 EVALUATION TESTS DEFINITION
---

# EV_p083_4_4_1_evaluation_tests_definition_001

## Evidence text
4.4.1 EVALUATION TESTS DEFINITION

257. This subsection defines the specific evaluation tests for Non-Physical True Random Number Generators, as established by CCN, which must be performed by the tester to complete the evaluation tasks in accordance with the specific CCN-NPTRNG requirements.

4.4.1.1 DESIGN REVIEW

258. This topic defines the evaluation tests required to fulfill the CCN-NPTRNG- DESIGN evaluation task.

4.4.1.1.1 Noise Sources - The TOE shall [NPTRNG.01] collect raw random numbers from different non- physical noise sources and comply with the specific notes listed in the table below:

Noise Sources CCN Class Notes CCN-NPTRNG Note 52

Table 22. Noise Sources – Notes

Note 52 [Noise Source Conditions]

A CCN-NPTRNG-compliant NPTRNG may use any data source as a noise source, provided it is subject to heuristic analysis and there is a compelling technical explanation of its unpredictability under the defined operational environment (e.g., physical platform, CPU type, virtualization constraints, entropy relevant parameters, or required security features). Note that non-physical noise sources exhibit a strong dependence on the operational environment of the TOE. Thus, the evaluation of a CCN-NPTRNG shall be performed for a concrete operational environment, and results from one shall not be extrapolated to others. The TOE may collect raw random numbers from (extra) non-evaluated noise sources, but in that case, no entropy content shall be accounted for.

- The tester shall perform the following evaluation test:

CCN-NPTRNG-DESIGN/Sources Inputs

Verify (using I_TDS_NP and I_IMP_NP) that: I_TDS_NP - The TOE collects raw random numbers from different non- I_IMP_NP physical noise sources. CCN-NPTRNG-DESIGN/Sources Inputs - Verify that the TOE complies with the specific notes listed in Table 22.

4.4.1.1.2 Entropy Pool - The TOE shall [NPTRNG.02]: - Implement an entropy pool and an entropy counter that tracks the estimated amount of entropy currently stored in

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4.4.1 EVALUATION TESTS DEFINITION. It supports [[4.4.1_EVALUATION_TESTS_DEFINITION|4.4.1 EVALUATION TESTS DEFINITION]].

## Relations
- Parent: [[4.4.1_EVALUATION_TESTS_DEFINITION|4.4.1 EVALUATION TESTS DEFINITION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[4.4.1_EVALUATION_TESTS_DEFINITION|4.4.1 EVALUATION TESTS DEFINITION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[4.4.1_EVALUATION_TESTS_DEFINITION|4.4.1 EVALUATION TESTS DEFINITION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[4.4.1_EVALUATION_TESTS_DEFINITION|4.4.1 EVALUATION TESTS DEFINITION]]

## Incoming edges
- [[4.4.1_EVALUATION_TESTS_DEFINITION|4.4.1 EVALUATION TESTS DEFINITION]] -> `evidenced_by`
- [[4.4.1_EVALUATION_TESTS_DEFINITION|4.4.1 EVALUATION TESTS DEFINITION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
