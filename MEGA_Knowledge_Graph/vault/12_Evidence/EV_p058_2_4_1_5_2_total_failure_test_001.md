---
id: evidence-section-2-4-1-5-2-total-failure-test
title: EV_p058_2_4_1_5_2_total_failure_test_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 58
page_end: 59
section_refs:
  - 2.4.1.5.2 Total Failure Test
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
  - 2.4.1.5.2 Total Failure Test
---

# EV_p058_2_4_1_5_2_total_failure_test_001

## Evidence text
2.4.1.5.2 Total Failure Test - The TOE shall [PTRNG.13] implement a Total Failure Test that detects if a total failure of the physical noise source occurs while the PTRNG is in operation and complies with the following specific notes:

Total Failure Test CCN Class Notes Note 35 CCN-PTRNG Note 36 Note 37

Table 12. Total Failure Test – Notes

Note 35 [Immediate Detection]

The Total Failure Test shall detect a complete failure of the noise source as soon as possible, preventing the output of internal random numbers with Note 35 [Immediate Detection] (essentially) zero entropy. The test shall act on the raw random numbers or even before.

Note 36 [Failure Modes]

The design of the Total Failure Test shall be justified by a detailed study of the noise source failure modes. This study shall identify technically plausible failure scenarios, describe their impact on the raw random signal and the resulting internal random numbers entropy, and explain how each scenario is reliably detected by the Total Failure Test. As an example (for a ring oscillator-based noise source): a ring oscillator may become locked due to aging or supply voltage failure, producing a static output signal with zero oscillation frequency.

Note 37 [Implementation]

The Total Failure Test shall be implemented by means of physical measurements (e.g., voltage, current, jitter) or statistical tests, provided they are sufficient to detect a complete entropy loss condition.

- The tester shall perform the following evaluation test:

CCN-PTRNG-HEALTH/TotalFailure Inputs

Verify that the evidence presented in I_HEALTH demonstrates the compliance of the Total Failure Test with the specific notes listed in Table 12. I_HEALTH If deemed necessary, perform additional independent checks or simulations to confirm the claimed detection performance.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.5.2 Total Failure Test. It supports [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]].

## Relations
- Parent: [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]]

## Incoming edges
- [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]] -> `evidenced_by`
- [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
