---
id: evidence-input-i-health-np
title: EV_p079_i_health_np_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 79
page_end: 80
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.3 INPUTS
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
  - I_HEALTH_NP
---

# EV_p079_i_health_np_001

## Evidence text
I_HEALTH_NP: Health Testing Evidence for NPTRNGs 246. This input shall include the documentation and evidence required to demonstrate that the NPTRNG implements effective Health Testing mechanisms. It shall describe the continuous tests used to monitor the quality of the raw random numbers during operation and detect entropy degradation or catastrophic failures. These tests shall follow the principles and statistical foundations established in [SP 800-90B], including either the Repetition Count Test and the Adaptive Proportion Test, or properly justified substitutes. The documentation shall detail how the failure thresholds are selected and how the statistical performance of the tests (e.g., false alarm and silent failure probabilities) is aligned with the operational characteristics of the TOE. 247. The input shall also describe the Start-Up Test, which must ensure that entropy- producing components function correctly before generating internal random numbers. It shall show that no internal output is allowed until the test is successfully passed and that the test covers the required number of samples. The input shall also demonstrate the inclusion of a Known Answer Test (KAT) for each deterministic component of the TOE. If the continuous tests are reused with adjusted thresholds or alternative procedures during Start-Up, the rationale for such modifications shall be clearly justified. 248. Finally, this input shall describe the alarm logic associated with the Health Tests. It shall show that the TOE blocks the output of internal random numbers in the event of test failures, and that these alarms prevent the output of weak or invalid data in case of entropy loss or source malfunction. The conditions triggering the alarms, the affected outputs, and the logic enforcing blocking must be documented and supported with implementation-level evidence. 249. This input shall include the concrete evidence necessary to fulfill the requirements established in [NPTRNG.06], [NPTRN

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.3 INPUTS. It supports [[I_HEALTH_NP]].

## Relations
- Parent: [[4.3_INPUTS|4.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_HEALTH_NP]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_HEALTH_NP]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_HEALTH_NP]]

## Incoming edges
- [[I_HEALTH_NP]] -> `evidenced_by`
- [[4.3_INPUTS|4.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
