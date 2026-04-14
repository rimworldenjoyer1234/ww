---
id: evidence-section-2-4-1-evaluation-tests-definition
title: EV_p035_2_4_1_evaluation_tests_definition_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 35
page_end: 65
section_refs:
  - 2.4.1 EVALUATION TESTS DEFINITION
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
  - 2.4.1 EVALUATION TESTS DEFINITION
---

# EV_p035_2_4_1_evaluation_tests_definition_001

## Evidence text
2.4.1 EVALUATION TESTS DEFINITION

186. This subsection defines the specific evaluation tests for Physical True Random Number Generators, as established by CCN, which must be performed by the tester to complete the evaluation tasks in accordance with the specific CCN- PTRNG requirements.

2.4.1.1 PTRNG DESIGN

187. This topic defines the evaluation tests required to fulfill the CCN-PTRNG-DESIGN evaluation task.

2.4.1.1.1 Functional Design Review - The TOE design shall [PTRNG.01] include a functional design description which follows the specific notes listed in the table below:

Functional Design Review CCN Class Notes Note 1 Note 2 Note 3 CCN-PTRNG Note 4 Note 5 Note 6

Table 2. Functional Design Review – Notes

Note 1 [Functional Design Description]

The functional design description shall: - Clearly identify and describe the blocks that constitute the required structure of a CCN-PTRNG (see the specific notes below) and explicitly define the boundary of the TOE. - Describe the internal operation of each block and its high-level interactions with the rest (data and control flows), providing sufficient detail to understand their joint contribution to the generation of internal random numbers that fulfill the requirements of this evaluation. - Specify the operational conditions under which the PTRNG is expected to operate, covering the entire admissible range of environmental conditions and the concrete operational environment. - Ensure consistency with the rest of the evaluation inputs. Note 1 [Functional Design Description] - Enable traceability with the implementation evidence provided in I_IMP.

Note 2 [Analog Noise Source]

The functional design description shall clearly identify the Analog Noise Source as the component that harnesses the physical phenomenon which generates the inherent unpredictability of the PTRNG. This component shall not perform any digitization; its output is the raw random signal.

Note 3 [Digitizer]

The functional design description shal

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1 EVALUATION TESTS DEFINITION. It supports [[2.4.1_EVALUATION_TESTS_DEFINITION|2.4.1 EVALUATION TESTS DEFINITION]].

## Relations
- Parent: [[2.4.1_EVALUATION_TESTS_DEFINITION|2.4.1 EVALUATION TESTS DEFINITION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1_EVALUATION_TESTS_DEFINITION|2.4.1 EVALUATION TESTS DEFINITION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1_EVALUATION_TESTS_DEFINITION|2.4.1 EVALUATION TESTS DEFINITION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1_EVALUATION_TESTS_DEFINITION|2.4.1 EVALUATION TESTS DEFINITION]]

## Incoming edges
- [[2.4.1_EVALUATION_TESTS_DEFINITION|2.4.1 EVALUATION TESTS DEFINITION]] -> `evidenced_by`
- [[2.4.1_EVALUATION_TESTS_DEFINITION|2.4.1 EVALUATION TESTS DEFINITION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
