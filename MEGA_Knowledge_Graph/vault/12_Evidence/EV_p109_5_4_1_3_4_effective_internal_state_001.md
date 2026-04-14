---
id: evidence-section-5-4-1-3-4-effective-internal-state
title: EV_p109_5_4_1_3_4_effective_internal_state_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 109
page_end: 110
section_refs:
  - 5.4.1.3.4 Effective Internal State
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
  - 5.4.1.3.4 Effective Internal State
---

# EV_p109_5_4_1_3_4_effective_internal_state_001

## Evidence text
5.4.1.3.4 Effective Internal State 301. The effective internal state refers to the portion of the DRNG’s internal state that determines future outputs and contains usable entropy. Its size is directly related to the DRNG’s security strength. - The TOE shall [DRNG.08] have an effective internal state that comprises at least 246 bits, and comply with the specific note listed in the table below:

Effective Internal State CCN Class Notes CCN-DRNG Note 80

Table 37. Effective Internal State – Notes Note 80 [Attacker Assumption.1]

The effective internal state and its size shall be determined under the assumption that the attacker knows a large number of internal random numbers. For the reseeding procedure, the least favorable scenario shall be assumed where an attacker knows the previous internal state. In particular, the following (conceivable) reasoning will not be accepted for verifying this requirement: since immediately after the seeding procedure/reseeding procedure an attacker did not have a chance to collect any information about the DRNG, any part of the internal state (apart from publicly known input) is unknown and thus effective.

- The tester shall perform the following evaluation test:

CCN-DRNG-ALGORITHMIC/DRG.3.3 Inputs

Review I_VQ_DRNG to verify that: - The TOE has an effective internal state that comprises at least 246 bits. I_VQ_DRNG - The effective internal state of the TOE complies with the specific note listed in Table 37.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.4.1.3.4 Effective Internal State. It supports [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]].

## Relations
- Parent: [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]]

## Incoming edges
- [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]] -> `evidenced_by`
- [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
