---
id: evidence-section-2-4-1-5-3-start-up-test
title: EV_p059_2_4_1_5_3_start_up_test_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 59
page_end: 60
section_refs:
  - 2.4.1.5.3 Start-Up Test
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
  - 2.4.1.5.3 Start-Up Test
---

# EV_p059_2_4_1_5_3_start_up_test_001

## Evidence text
2.4.1.5.3 Start-Up Test - The TOE shall [PTRNG.14] apply a Start-Up Test after the RNG has been started. It shall be designed to detect a total failure of the physical noise source and severe statistical weaknesses. The TOE shall not output any internal random numbers before the Start-Up Test has been passed. It shall comply with the following specific notes: Start-Up Test CCN Class Notes Note 38 CCN-PTRNG Note 39 Note 40

Table 13. Start-Up Test – Notes

Note 38 [Warm-Up]

If the noise source requires a warm-up period after powering up, the Start-Up Test shall be applied after the warm-up period.

Note 39 [Detection Objective]

The Start-Up Test shall cover detection of a total failure and severe statistical weaknesses. A reasonable approach is to apply the Online Test and the Total Failure Test with (possible) adjusted evaluation rules suitable for start-up conditions. In this case, those adjustments shall be justified in line with the nature of the tests. If alternative test methods are used, they shall meet equivalent requirements for failure detection and statistical weakness coverage as the Online Test and the Total Failure Test.

Note 40 [Known Answer Test]

The Start-Up Test shall include a Known Answer Test (KAT) for each deterministic component of the PTRNG.

- The tester shall perform the following evaluation test:

CCN-PTRNG-HEALTH/StartUp Inputs

Verify, using I_HEALTH, that the PTRNG does not output any internal random number until the Start-Up Test has passed with success. Verify that the evidence presented in I_HEALTH demonstrates the I_HEALTH compliance of the Start-Up Test with the specific notes listed in Table 13. If deemed necessary, perform additional independent checks or simulations to confirm the claimed detection performance.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.5.3 Start-Up Test. It supports [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]].

## Relations
- Parent: [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]]

## Incoming edges
- [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]] -> `evidenced_by`
- [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
