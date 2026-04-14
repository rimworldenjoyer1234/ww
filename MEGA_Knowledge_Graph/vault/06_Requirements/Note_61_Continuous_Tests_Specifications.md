---
id: note-61
title: "Note 61 [Continuous Tests Specifications]"
type: note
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
aliases:
  - Continuous Tests Specifications
  - Note 61
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 61 [Continuous Tests Specifications]

## Normative note
Note 61 [Continuous Tests Specifications]

The continuous tests shall include: - A test aiming to detect whether some value is consecutively repeated many more times than expected. This shall consist of one of the following: o The Repetition Count Test defined in Section 4.4.1 from [SP 800- 90B]. It is designed to quickly detect catastrophic failures that cause the noise source to become "stuck" on a single output value for a long period of time. o A developer-defined test that meets the requirements for a substitution of the Repetition Count Test, as described in Section 4.5 from [SP 800-90B]. - A test aiming to detect whether some value becomes much more common in the sequence of noise source outputs than expected, given the assessed entropy per sample of the source. This shall consist of one of the following: o The Adaptive Proportion Test defined in Section 4.4.2 from [SP 800-90B]. It is designed to detect a large loss of entropy. o A developer-defined test that meets the requirements for a substitution of the Adaptive Proportion Test, as described in Section 4.5 from [SP 800-90B]. Note 61 [Continuous Tests Specifications] In addition, the selected continuous tests shall comply with the requirements specified in Section 4.3 from [SP 800-90B].

## Role in Source Document
This note is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.1 Continuous Tests.

## Relations
- Parent: [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]], [[CCN-NPTRNG]], [[CCN-NPTRNG-HEALTH]], [[Table_27_Continuous_Test_Notes|Table 27. Continuous Test – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p090_note_61_continuous_tests_specifications_001]]

## Evidence
- Pages 90 to 91: Note 61 [Continuous Tests Specifications] The continuous tests shall include: - A test aiming to detect whether some value is consecutively repeated many more times than expected. This shall consist of one of the following: o The Repetition Count Test defined in Section 4.4.1 from [SP 800- 90B]. It is designed to quickly detect catastrophic failures that cause the noise source to become "stuck" on a single output value for a long period of time. o A developer-defined test that meets the requirements for a substitution of the Repetition Count Test, as described in Section 4.5 from [SP 800-90...
- Evidence notes: [[EV_p090_note_61_continuous_tests_specifications_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p090_note_61_continuous_tests_specifications_001]]
- `part_of` -> [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]]

## Incoming edges
- [[CCN-NPTRNG-HEALTH_ContinuousTest|CCN-NPTRNG-HEALTH/ContinuousTest]] -> `constrained_by`
- [[NPTRNG.06]] -> `constrained_by`
- [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]] -> `has_note`
- [[CCN-NPTRNG]] -> `has_note`
- [[CCN-NPTRNG-HEALTH]] -> `has_note`
- [[Table_27_Continuous_Test_Notes|Table 27. Continuous Test – Notes]] -> `has_note`
- [[EV_p090_note_61_continuous_tests_specifications_001]] -> `references`
