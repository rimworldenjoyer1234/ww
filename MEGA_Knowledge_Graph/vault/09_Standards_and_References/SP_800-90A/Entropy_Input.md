---
id: sp90a-input-entropy-input
title: Entropy Input
type: input
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 13
page_end: 13
section_refs:
  - 7.1 Entropy Input
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Entropy Input

## Input description
7.1 Entropy Input

Entropy input is provided to a DRBG mechanism for the seed (see Section 8.6) using a randomness source. The entropy input and the seed shall be kept secret. The secrecy of this information provides the basis for the security of the DRBG. At a minimum, the randomness source shall provide input that supports the security strength requested by the DRBG mechanism. Appropriate randomness sources are discussed in Section 8.6.5. Ideally, the entropy input would have full entropy; however, the DRBG mechanisms have been specified so that input with full entropy is not required. This is accommodated by allowing the length of the entropy input to be longer than the required entropy (expressed in bits), as long as the total entropy meets the requirements of the DRBG mechanism. The entropy input can be defined to be of variable length (within specified limits), as well as fixed length. In all cases, the DRBG mechanism expects that when entropy input is requested, the returned bitstring will contain at least the requested amount of entropy. Additional entropy beyond the amount requested is not required, but is desirable.

## Role in Source Document
This input is grounded in SP 800-90A Rev. 1 and traced to 7.1 Entropy Input.

## Relations
- Parent: [[DRBG_Mechanism|DRBG Mechanism]], [[09_Standards_and_References/SP_800-90A/Seed_Material|Seed Material]]
- Children: None recorded.
- Related concepts: [[SP800-90B_Entropy_Source_Output|Entropy Source Output]]
- Required by: [[DRBG_Mechanism|DRBG Mechanism]]
- Inputs: [[Reseed_Function|Reseed Function]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p013_entropy_input_001]]

## Evidence
- Pages 13 to 13: 7.1 Entropy Input Entropy input is provided to a DRBG mechanism for the seed (see Section 8.6) using a randomness source. The entropy input and the seed shall be kept secret. The secrecy of this information provides the basis for the security of the DRBG. At a minimum, the randomness source shall provide input that supports the security strength requested by the DRBG mechanism. Appropriate randomness sources are discussed in Section 8.6.5. Ideally, the entropy input would have full entropy; however, the DRBG mechanisms have been specified so that input with full entropy is not required. Thi...
- Evidence notes: [[EV_90A_p013_entropy_input_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `depends_on` -> [[SP800-90B_Entropy_Source_Output|Entropy Source Output]]
- `described_in` -> [[7.1_Entropy_Input|7.1 Entropy Input]]
- `evidenced_by` -> [[EV_90A_p013_entropy_input_001]]

## Incoming edges
- [[7.1_Entropy_Input|7.1 Entropy Input]] -> `defines`
- [[09_Standards_and_References/SP_800-90A/Seed|Seed]] -> `depends_on`
- [[DRBG_Mechanism|DRBG Mechanism]] -> `has_input`
- [[09_Standards_and_References/SP_800-90A/Seed_Material|Seed Material]] -> `includes`
- [[Randomness_Source|Randomness Source]] -> `produces`
- [[EV_90A_p013_entropy_input_001]] -> `references`
- [[Reseed_Function|Reseed Function]] -> `reseeds_with`
- [[Figure_1_DRBG_Functional_Model|Figure 1. DRBG Functional Model]] -> `summarizes`
- [[Figure_5_Seed_Construction_for_Instantiation|Figure 5. Seed Construction for Instantiation]] -> `summarizes`
- [[Figure_6_Seed_Construction_for_Reseeding|Figure 6. Seed Construction for Reseeding]] -> `summarizes`
