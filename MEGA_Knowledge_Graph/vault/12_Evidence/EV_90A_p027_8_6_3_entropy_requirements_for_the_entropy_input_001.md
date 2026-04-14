---
id: evidence-sp90a-section-8-6-3-entropy-requirements-for-the-entropy-input
title: EV_90A_p027_8_6_3_entropy_requirements_for_the_entropy_input_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 27
page_end: 28
section_refs:
  - 8.6.3 Entropy Requirements for the Entropy Input
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 8.6.3 Entropy Requirements for the Entropy Input
---

# EV_90A_p027_8_6_3_entropy_requirements_for_the_entropy_input_001

## Evidence text
8.6.3 Entropy Requirements for the Entropy Input

The entropy input shall have entropy that is equal to or greater than the security strength of the instantiation. Additional entropy may be provided in the nonce or the optional personalization string during instantiation, or in the additional input during reseeding and generation, but this is not required and does not increase the “official” security strength of the DRBG instantiation that is recorded in the internal state. The use of more entropy than the minimum value will offer a

3 See each DRBG mechanism specification for the value that is used. security “cushion”. This may be useful if the assessment of the entropy provided in the entropy input is incorrect. Having more entropy than the assessed amount is acceptable; having less entropy than the assessed amount could be fatal to security. The presence of more entropy than is required, especially during the instantiation, will provide a higher level of assurance than the minimum required entropy.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 8.6.3 Entropy Requirements for the Entropy Input. It supports [[8.6.3_Entropy_Requirements_for_the_Entropy_Input|8.6.3 Entropy Requirements for the Entropy Input]].

## Relations
- Parent: [[8.6.3_Entropy_Requirements_for_the_Entropy_Input|8.6.3 Entropy Requirements for the Entropy Input]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[8.6.3_Entropy_Requirements_for_the_Entropy_Input|8.6.3 Entropy Requirements for the Entropy Input]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[8.6.3_Entropy_Requirements_for_the_Entropy_Input|8.6.3 Entropy Requirements for the Entropy Input]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[8.6.3_Entropy_Requirements_for_the_Entropy_Input|8.6.3 Entropy Requirements for the Entropy Input]]

## Incoming edges
- [[8.6.3_Entropy_Requirements_for_the_Entropy_Input|8.6.3 Entropy Requirements for the Entropy Input]] -> `evidenced_by`
- [[8.6.3_Entropy_Requirements_for_the_Entropy_Input|8.6.3 Entropy Requirements for the Entropy Input]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
