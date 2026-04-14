---
id: evidence-section-5-4-1-3-3-request-length
title: EV_p108_5_4_1_3_3_request_length_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 108
page_end: 109
section_refs:
  - 5.4.1.3.3 Request Length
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
  - 5.4.1.3.3 Request Length
---

# EV_p108_5_4_1_3_3_request_length_001

## Evidence text
5.4.1.3.3 Request Length - The TOE shall [DRNG.07] accept requests that comprise a maximum length of 219 bits, and comply with the specific notes listed in the table below:

Request Length CCN Class Notes Note 78 CCN-DRNG Note 79

Table 36. Request Length – Notes

Note 78 [Request Counter]

The TOE shall implement a counter for the number of internal random numbers necessary per request.

Note 79 [Zeroize Non-Output Bits]

Any internal random number bits not included in the response to the request shall not be stored and must be securely destroyed.

- The tester shall perform the following evaluation test:

CCN-DRNG-ALGORITHMIC/DRG.3.2 Inputs

Review I_VQ_DRNG to verify that: - The TOE accepts requests that comprise a maximum length of 219 bits. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 36.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.4.1.3.3 Request Length. It supports [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]].

## Relations
- Parent: [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]]

## Incoming edges
- [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]] -> `evidenced_by`
- [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
