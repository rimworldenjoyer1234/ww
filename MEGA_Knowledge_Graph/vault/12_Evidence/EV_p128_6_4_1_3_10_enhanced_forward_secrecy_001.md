---
id: evidence-section-6-4-1-3-10-enhanced-forward-secrecy
title: EV_p128_6_4_1_3_10_enhanced_forward_secrecy_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 128
page_end: 129
section_refs:
  - 6.4.1.3.10 Enhanced Forward Secrecy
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
  - 6.4.1.3.10 Enhanced Forward Secrecy
---

# EV_p128_6_4_1_3_10_enhanced_forward_secrecy_001

## Evidence text
6.4.1.3.10 Enhanced Forward Secrecy 328. This subsection defines the requirements for achieving enhanced forward secrecy in DRNGs belonging to functionality class CCN-EDRNG, which constitutes the fundamental difference with respect to CCN-DRNG functionality class. 329. Enhanced forward secrecy can only be achieved by periodically introducing fresh entropy, through reseeding procedures or by properly incorporating high- entropy additional input into the internal state. - The TOE shall [EDRNG.14] provide enhanced forward secrecy and comply with the specific note listed in the table below: Enhanced Forward Secrecy CCN Class Notes CCN-EDRNG Note 88

Table 54. Enhanced Forward Secrecy – Notes

Note 88 [DRG.4.10]

Enhanced forward secrecy shall be achieved by the reseeding procedure or by high-entropy additional input such as that the effective internal state has a min-entropy of, at least, 240 bits. Both methods can be applied by the EDRNG. By employing the above-mentioned methods, enhanced forward secrecy can be provided on demand, based on a designated condition or by following a time-based policy. As a minimum requirement, until the next reseeding procedure, or the next high-entropy additional input is injected, at most 217 internal random number bits shall be generated. The concrete procedure followed by the TOE to achieve enhanced forward secrecy shall be documented and justified.

- The tester shall perform the following evaluation test:

CCN-EDRNG-ALGORITHMIC/DRG.4.10 Inputs

Review I_VQ_DRNG (or I_90A) to verify that: I_VQ_DRNG - The TOE provides enhanced forward secrecy. I_90A - The TOE complies with the specific note listed in Table 54.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6.4.1.3.10 Enhanced Forward Secrecy. It supports [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]].

## Relations
- Parent: [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]]

## Incoming edges
- [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]] -> `evidenced_by`
- [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
