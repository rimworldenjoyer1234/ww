---
id: evidence-section-3-4-1-evaluation-tests-definition
title: EV_p070_3_4_1_evaluation_tests_definition_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 70
page_end: 75
section_refs:
  - 3.4.1 EVALUATION TESTS DEFINITION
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
  - 3.4.1 EVALUATION TESTS DEFINITION
---

# EV_p070_3_4_1_evaluation_tests_definition_001

## Evidence text
3.4.1 EVALUATION TESTS DEFINITION

218. This subsection defines the specific evaluation tests for Hybrid Physical True Random Number Generators, as established by CCN, which must be performed by the tester to complete the evaluation tasks in accordance with the specific CCN-HPTRNG requirements.

3.4.1.1 HPTRNG DESIGN

219. This topic defines the evaluation tests required to fulfill the CCN-HPTRNG- DESIGN evaluation task.

3.4.1.1.1 Composite Design - The TOE shall [HPTRNG.01]: - Be designed as a composite construction that integrates an inner PTRNG and a DRNG post-processing component. - Comply with the specific note listed in the table below:

Composite Design CCN Class Notes CCN-HPTRNG Note 47

Table 18. Composite Design – Notes

Note 47 [Integration Evidence]

The design and implementation evidence shall describe how the PTRNG and the DRNG components are integrated within the TOE. This shall include: - A clear identification of both components and their roles. - An indication of whether they are implemented on the same platform and technology or not (e.g., the PTRNG is HW-based, but the DRNG component can be implemented in software). - A description of the internal interface between the components and how they interact at the logical level. - Implementation (source code) evidence for the internal interface.

- The tester shall perform the following evaluation test: CCN-HPTRNG-DESIGN/CompositeDesign Inputs

Review I_HPTRNG in order to: - Verify that it provides a consistent and complete description and implementation evidence of the integration between the CCN-PTRNG and CCN-DRNG components that form the TOE. - Confirm that the composite structure is clearly explained I_HPTRNG in the design documentation, including the interface between both components, and that the actual implementation corresponds faithfully to this description. - Verify that the evidence complies with the specific note listed in Table 18.

3.4.1.2 ENTROPY SOURCE EVALUATION

220. This topic defin

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3.4.1 EVALUATION TESTS DEFINITION. It supports [[3.4.1_EVALUATION_TESTS_DEFINITION|3.4.1 EVALUATION TESTS DEFINITION]].

## Relations
- Parent: [[3.4.1_EVALUATION_TESTS_DEFINITION|3.4.1 EVALUATION TESTS DEFINITION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[3.4.1_EVALUATION_TESTS_DEFINITION|3.4.1 EVALUATION TESTS DEFINITION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[3.4.1_EVALUATION_TESTS_DEFINITION|3.4.1 EVALUATION TESTS DEFINITION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[3.4.1_EVALUATION_TESTS_DEFINITION|3.4.1 EVALUATION TESTS DEFINITION]]

## Incoming edges
- [[3.4.1_EVALUATION_TESTS_DEFINITION|3.4.1 EVALUATION TESTS DEFINITION]] -> `evidenced_by`
- [[3.4.1_EVALUATION_TESTS_DEFINITION|3.4.1 EVALUATION TESTS DEFINITION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
