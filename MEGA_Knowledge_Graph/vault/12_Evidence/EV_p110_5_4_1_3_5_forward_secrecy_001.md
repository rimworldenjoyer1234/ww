---
id: evidence-section-5-4-1-3-5-forward-secrecy
title: EV_p110_5_4_1_3_5_forward_secrecy_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 110
page_end: 111
section_refs:
  - 5.4.1.3.5 Forward Secrecy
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
  - 5.4.1.3.5 Forward Secrecy
---

# EV_p110_5_4_1_3_5_forward_secrecy_001

## Evidence text
5.4.1.3.5 Forward Secrecy - The TOE shall [DRNG.09] provide forward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below:

Forward Secrecy CCN Class Notes Note 81 CCN-DRNG Note 82 Note 83

Table 38. Forward Secrecy – Notes

Note 81 [Algorithmic Properties.1]

Forward secrecy and backward secrecy requirements shall be guaranteed by the algorithmic properties of the DRNG, i.e., by the interaction of the state transition function and the output function. A lack of algorithmic properties cannot be compensated for by other measures, e.g., by high-entropy additional input. Note 82 [Attacker Assumption.2]

When providing the forward secrecy and the backward secrecy properties, it shall be assumed that an attacker knows a sequence of internal random numbers generated within one or several requests.

Note 83 [Security Strength]

In the context of forward secrecy, backward secrecy and enhanced backward secrecy for k-bit output strings the security strength (of cryptographic mechanisms) shall not be significantly lower than 240 bits.

- The tester shall perform the following evaluation test:

CCN-DRNG-ALGORITHMIC/DRG.3.5 Inputs

Review I_VQ_DRNG to verify that: - The TOE provides forward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table 38.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.4.1.3.5 Forward Secrecy. It supports [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]].

## Relations
- Parent: [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]]

## Incoming edges
- [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]] -> `evidenced_by`
- [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
