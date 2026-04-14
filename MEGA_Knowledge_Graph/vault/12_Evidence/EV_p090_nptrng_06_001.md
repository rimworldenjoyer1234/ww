---
id: evidence-req-nptrng-06
title: EV_p090_nptrng_06_001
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
  - NPTRNG.06
---

# EV_p090_nptrng_06_001

## Evidence text
- The TOE shall [NPTRNG.06] implement continuous tests that check the quality of the raw random numbers while the TOE is in operation, aiming to detect entropy degradation and catastrophic failures in its underlying noise sources, and comply with the following specific notes:

Continuous Test CCN Class Notes Note 61 CCN-NPTRNG Note 62 Note 63 Table 27. Continuous Test – Notes

Note 61 [Continuous Tests Specifications]

The continuous tests shall include: - A test aiming to detect whether some value is consecutively repeated many more times than expected. This shall consist of one of the following: o The Repetition Count Test defined in Section 4.4.1 from [SP 800- 90B]. It is designed to quickly detect catastrophic failures that cause the noise source to become "stuck" on a single output value for a long period of time. o A developer-defined test that meets the requirements for a substitution of the Repetition Count Test, as described in Section 4.5 from [SP 800-90B]. - A test aiming to detect whether some value becomes much more common in the sequence of noise source outputs than expected, given the assessed entropy per sample of the source. This shall consist of one of the following: o The Adaptive Proportion Test defined in Section 4.4.2 from [SP 800-90B]. It is designed to detect a large loss of entropy. o A developer-defined test that meets the requirements for a substitution of the Adaptive Proportion Test, as described in Section 4.5 from [SP 800-90B]. Note 61 [Continuous Tests Specifications] In addition, the selected continuous tests shall comply with the requirements specified in Section 4.3 from [SP 800-90B].

Note 62 [Failure Modes]

The design of the implemented continuous tests shall be justified by a detailed study of all possible noise source failure modes. This study shall identify technically plausible failure scenarios, describe their impact on the raw random numbers and explain how each scenario is reliably detected by the tests. This study shall

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.1 Continuous Tests. It supports [[NPTRNG.06]].

## Relations
- Parent: [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[NPTRNG.06]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[NPTRNG.06]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[NPTRNG.06]]

## Incoming edges
- [[NPTRNG.06]] -> `evidenced_by`
- [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
