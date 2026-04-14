---
id: evidence-sp90a-section-7-1-entropy-input
title: EV_90A_p020_7_1_entropy_input_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 20
page_end: 20
section_refs:
  - 7.1 Entropy Input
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
  - 7.1 Entropy Input
---

# EV_90A_p020_7_1_entropy_input_001

## Evidence text
7.1 Entropy Input

Entropy input is provided to a DRBG mechanism for the seed (see Section 8.6) using a randomness source. The entropy input and the seed shall be kept secret. The secrecy of this information provides the basis for the security of the DRBG. At a minimum, the randomness source shall provide input that supports the security strength requested by the DRBG mechanism. Appropriate randomness sources are discussed in Section 8.6.5. Ideally, the entropy input would have full entropy; however, the DRBG mechanisms have been specified so that input with full entropy is not required. This is accommodated by allowing the length of the entropy input to be longer than the required entropy (expressed in bits), as long as the total entropy meets the requirements of the DRBG mechanism. The entropy input can be defined to be of variable length (within specified limits), as well as fixed length. In all cases, the DRBG mechanism expects that when entropy input is requested, the returned bitstring will contain at least the requested amount of entropy. Additional entropy beyond the amount requested is not required, but is desirable.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 7.1 Entropy Input. It supports [[7.1_Entropy_Input|7.1 Entropy Input]].

## Relations
- Parent: [[7.1_Entropy_Input|7.1 Entropy Input]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[7.1_Entropy_Input|7.1 Entropy Input]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[7.1_Entropy_Input|7.1 Entropy Input]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[7.1_Entropy_Input|7.1 Entropy Input]]

## Incoming edges
- [[7.1_Entropy_Input|7.1 Entropy Input]] -> `evidenced_by`
- [[7.1_Entropy_Input|7.1 Entropy Input]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
