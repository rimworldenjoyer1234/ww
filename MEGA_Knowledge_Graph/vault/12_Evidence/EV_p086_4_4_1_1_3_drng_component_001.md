---
id: evidence-section-4-4-1-1-3-drng-component
title: EV_p086_4_4_1_1_3_drng_component_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 86
page_end: 87
section_refs:
  - 4.4.1.1.3 DRNG Component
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
  - 4.4.1.1.3 DRNG Component
---

# EV_p086_4_4_1_1_3_drng_component_001

## Evidence text
4.4.1.1.3 DRNG Component - The TOE shall [NPTRNG.03]: - Employ a DRNG that is compliant to the CCN-DRNG functionality class acting as its post-processing component, which takes the intermediate random numbers as input and outputs the internal random numbers. - Comply with the specific note listed in the table below:

DRNG Component CCN Class Notes CCN-NPTRNG Note 56

Table 24. DRNG Component – Notes

Note 56 [Fresh Entropy]

The TOE shall input its intermediate random numbers into the DRNG post- processing component by its reseeding procedure or as additional input, and it shall be guaranteed that it never outputs more internal random number bits than indicated by the current value of the entropy counter. If the reseeding procedure is used to incorporate the intermediate random numbers, the state transition function of the DRNG shall be applied after the last internal random number has been generated. When the PTRNG starts, the internal state of the DRNG (used as the cryptographic post-processing component) has not yet received any entropy from the intermediate random numbers. Thus, only during start-up may a seeding procedure be used instead of a reseeding procedure. Note: The requirement [NPTRNG.03] shall be justified in the context of the seeding and reseeding procedures and/or the additional input mechanism of the DRNG component used by the TOE.

- The tester shall perform the following evaluation test: CCN-NPTRNG-DESIGN/DRNG Inputs

Perform an evaluation in accordance with the present methodology to confirm that the DRNG post-processing component implemented by the TOE belongs to the CCN- I_VQ_DRNG DRNG functionality class. I_90A Additionally, verify, in the context of DRNG evaluation, that I_IMP_DRNG the TOE inputs its intermediate random numbers into the DRNG post-processing component by its reseeding procedure or as additional input and that the TOE complies with the specific note listed in Table 24.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4.4.1.1.3 DRNG Component. It supports [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]].

## Relations
- Parent: [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]]

## Incoming edges
- [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]] -> `evidenced_by`
- [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
