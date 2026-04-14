---
id: evidence-section-4-4-1-3-3-health-testing-alarms
title: EV_p093_4_4_1_3_3_health_testing_alarms_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 93
page_end: 94
section_refs:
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
  - 4.4.1.3.3 Health Testing Alarms
---

# EV_p093_4_4_1_3_3_health_testing_alarms_001

## Evidence text
4.4.1.3.3 Health Testing Alarms - The TOE shall [NPTRNG.08] implement alarm logic associated with the failure conditions detected by the Health Tests, and shall comply with the specific note in the table below:

Health Testing Alarms CCN Class Notes CCN-NPTRNG Note 67

Table 29. Health Testing Alarms – Notes

Note 67 [Health Testing Alarms]

When the health tests fail, the entropy source shall notify the consuming application of the error condition. Note 67 [Health Testing Alarms] The TOE shall only permit the output of internal random numbers once a signal result of the Start-Up Test confirms that the test has been successfully passed. An alarm signal resulting from the continuous tests shall be raised to prevent the output of internal random numbers when: - There is a significant decrease in the entropy of the generated random numbers. It shall be ensured that no internal random numbers with insufficient entropy are output. - Noise source failures occur. Any internal random numbers that depend on any raw random number that has been generated after the total failure of the physical noise source shall be output. In any case, it shall be proven that the alarm logic for the Health Tests is correctly implemented and ensures the required blocking of internal random numbers as specified.

- The tester shall perform the following evaluation test:

CCN-NPTRNG-HEALTH/Alarms Inputs

Verify, using I_HEALTH_NP that alarm logic is implemented for the failure conditions detected by the Start-Up Test and continuous tests as specified. I_HEALTH_NP Verify, using I_HEALTH_NP, the requirements expressed in the note listed in Table 29.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4.4.1.3.3 Health Testing Alarms. It supports [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]].

## Relations
- Parent: [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]]

## Incoming edges
- [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]] -> `evidenced_by`
- [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
