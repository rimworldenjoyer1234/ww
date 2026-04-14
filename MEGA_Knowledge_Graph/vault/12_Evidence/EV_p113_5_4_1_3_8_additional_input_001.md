---
id: evidence-section-5-4-1-3-8-additional-input
title: EV_p113_5_4_1_3_8_additional_input_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 113
page_end: 114
section_refs:
  - 5.4.1.3.8 Additional Input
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
  - 5.4.1.3.8 Additional Input
---

# EV_p113_5_4_1_3_8_additional_input_001

## Evidence text
5.4.1.3.8 Additional Input 302. A reasonable design strategy to prevent additional input from weakening the DRNG is to employ a state transition function whose core is based on a cryptographic hash function, using it to incorporate the additional input into the internal state. However, depending on the specific DRNG design, simpler state transition functions may also be suitable. - If additional input is permitted, the TOE shall [DRNG.12] accept additional input that does not weaken the strength of the DRNG even if an attacker is able to control the additional input, and comply with the specific note listed in the table below:

Additional Input CCN Class Notes CCN-DRNG Note 81 Table 41. Additional Input – Notes - The tester shall perform the following evaluation test:

CCN-DRNG-ALGORITHMIC/DRG.3.8 Inputs

Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE accepts additional input that does not weaken I_VQ_DRNG the strength of the DRNG even if an attacker is able to I_IMP_DRNG control the additional input. - The TOE complies with the specific note listed in Table 41.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.4.1.3.8 Additional Input. It supports [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]].

## Relations
- Parent: [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]]

## Incoming edges
- [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]] -> `evidenced_by`
- [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
