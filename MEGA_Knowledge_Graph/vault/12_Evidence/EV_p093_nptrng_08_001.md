---
id: evidence-req-nptrng-08
title: EV_p093_nptrng_08_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 93
page_end: 94
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.3 HEALTH TESTING REVIEW
  - 4.4.1.3.3 Health Testing Alarms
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
  - NPTRNG.08
---

# EV_p093_nptrng_08_001

## Evidence text
- The TOE shall [NPTRNG.08] implement alarm logic associated with the failure conditions detected by the Health Tests, and shall comply with the specific note in the table below:

Health Testing Alarms CCN Class Notes CCN-NPTRNG Note 67

Table 29. Health Testing Alarms – Notes

Note 67 [Health Testing Alarms]

When the health tests fail, the entropy source shall notify the consuming application of the error condition. Note 67 [Health Testing Alarms] The TOE shall only permit the output of internal random numbers once a signal result of the Start-Up Test confirms that the test has been successfully passed. An alarm signal resulting from the continuous tests shall be raised to prevent the output of internal random numbers when: - There is a significant decrease in the entropy of the generated random numbers. It shall be ensured that no internal random numbers with insufficient entropy are output. - Noise source failures occur. Any internal random numbers that depend on any raw random number that has been generated after the total failure of the physical noise source shall be output. In any case, it shall be proven that the alarm logic for the Health Tests is correctly implemented and ensures the required blocking of internal random numbers as specified.

- The tester shall perform the following evaluation test:

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.3 Health Testing Alarms. It supports [[NPTRNG.08]].

## Relations
- Parent: [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[NPTRNG.08]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[NPTRNG.08]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[NPTRNG.08]]

## Incoming edges
- [[NPTRNG.08]] -> `evidenced_by`
- [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
