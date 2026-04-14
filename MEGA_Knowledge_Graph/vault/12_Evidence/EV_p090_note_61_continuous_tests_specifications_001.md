---
id: evidence-note-61
title: EV_p090_note_61_continuous_tests_specifications_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 90
page_end: 91
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.3 HEALTH TESTING REVIEW
  - 4.4.1.3.1 Continuous Tests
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
  - "Note 61 [Continuous Tests Specifications]"
---

# EV_p090_note_61_continuous_tests_specifications_001

## Evidence text
Note 61 [Continuous Tests Specifications]

The continuous tests shall include: - A test aiming to detect whether some value is consecutively repeated many more times than expected. This shall consist of one of the following: o The Repetition Count Test defined in Section 4.4.1 from [SP 800- 90B]. It is designed to quickly detect catastrophic failures that cause the noise source to become "stuck" on a single output value for a long period of time. o A developer-defined test that meets the requirements for a substitution of the Repetition Count Test, as described in Section 4.5 from [SP 800-90B]. - A test aiming to detect whether some value becomes much more common in the sequence of noise source outputs than expected, given the assessed entropy per sample of the source. This shall consist of one of the following: o The Adaptive Proportion Test defined in Section 4.4.2 from [SP 800-90B]. It is designed to detect a large loss of entropy. o A developer-defined test that meets the requirements for a substitution of the Adaptive Proportion Test, as described in Section 4.5 from [SP 800-90B]. Note 61 [Continuous Tests Specifications] In addition, the selected continuous tests shall comply with the requirements specified in Section 4.3 from [SP 800-90B].

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.1 Continuous Tests. It supports [[Note_61_Continuous_Tests_Specifications|Note 61 [Continuous Tests Specifications]]].

## Relations
- Parent: [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_61_Continuous_Tests_Specifications|Note 61 [Continuous Tests Specifications]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_61_Continuous_Tests_Specifications|Note 61 [Continuous Tests Specifications]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_61_Continuous_Tests_Specifications|Note 61 [Continuous Tests Specifications]]]

## Incoming edges
- [[Note_61_Continuous_Tests_Specifications|Note 61 [Continuous Tests Specifications]]] -> `evidenced_by`
- [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
