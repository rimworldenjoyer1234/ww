---
id: evidence-section-5-4-1-3-7-enhanced-backward-secrecy
title: EV_p112_5_4_1_3_7_enhanced_backward_secrecy_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 112
page_end: 113
section_refs:
  - 5.4.1.3.7 Enhanced Backward Secrecy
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
  - 5.4.1.3.7 Enhanced Backward Secrecy
---

# EV_p112_5_4_1_3_7_enhanced_backward_secrecy_001

## Evidence text
5.4.1.3.7 Enhanced Backward Secrecy - The TOE shall [DRNG.11] provide enhanced backward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below: - Alternatively, provide enhanced backward secrecy on the granularity level of requests, provided that the requests meet the condition of conceptual atomicity.

Enhanced Backward Secrecy CCN Class Notes Note 83 Note 84 CCN-DRNG Note 85 Note 86

Table 40. Enhanced Backward Secrecy – Notes

Note 84 [Algorithmic Properties.2]

Enhanced backward secrecy is an algorithmic property, as forward and backward secrecy properties, it shall be guaranteed by the algorithmic properties of the DRNG. It shall not be compensated for or supported by technical security measures that (are claimed to) prevent the internal state from being compromised or modified.

Note 85 [Attacker Assumption.3]

When providing enhanced backward secrecy property, it shall be assumed that an attacker knows the current internal state of the DRNG (after the request is performed) and (if relevant) the last additional input. In contrast to forward secrecy and backward secrecy, the size of the effective internal state is not relevant for enhanced backward secrecy—assuming that Note 85 [Attacker Assumption.3] sufficient entropy has been injected—since the attacker is assumed to have full knowledge of the internal state in any case.

Note 86 [One-way function]

The enhanced backward secrecy property essentially requires a state transition function that is a one-way function. This specific note is addressed in the CCN-DRNG-ALGORITHMIC/DRG.3.9 evaluation test.

- The tester shall perform the following evaluation test:

CCN-DRNG-ALGORITHMIC/DRG.3.7 Inputs

Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE provides enhanced backward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table I_I

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.4.1.3.7 Enhanced Backward Secrecy. It supports [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]].

## Relations
- Parent: [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]]

## Incoming edges
- [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]] -> `evidenced_by`
- [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
