---
id: evidence-sp90a-section-10-1-2-4-reseeding-an-hmac-drbg-instantiation
title: EV_90A_p055_10_1_2_4_reseeding_an_hmac_drbg_instantiation_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 55
page_end: 55
section_refs:
  - 10.1.2.4 Reseeding an HMAC_DRBG Instantiation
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
  - 10.1.2.4 Reseeding an HMAC_DRBG Instantiation
---

# EV_90A_p055_10_1_2_4_reseeding_an_hmac_drbg_instantiation_001

## Evidence text
10.1.2.4 Reseeding an HMAC_DRBG Instantiation

Notes for the reseed function specified in Section 9.2: The reseeding of an HMAC_DRBG instantiation requires a call to the Reseed_function specified in Section 9.2. Process step 6 of that function calls the reseed algorithm specified in this section. The values for min_length are provided in Table 2 of Section 10.1. The reseed algorithm: Let HMAC_DRBG_Update be the function specified in Section 10.1.2.2. The following process or its equivalent shall be used as the reseed algorithm for this DRBG mechanism (see step 6 of the reseed process in Section 9.2): HMAC_DRBG_Reseed_algorithm (working_state, entropy_input, additional_input): 1. working_state: The current values for V, Key and reseed_counter (see Section 10.1.2.1). 2. entropy_input: The string of bits obtained from the randomness source. 3. additional_input: The additional input string received from the consuming application. Note that the length of the additional_input string may be zero. Output: 1. new_working_state: The new values for V, Key and reseed_counter. HMAC_DRBG Reseed Process: 1. seed_material = entropy_input || additional_input. 2. (Key, V) = HMAC_DRBG_Update (seed_material, Key, V). 3. reseed_counter = 1. 4. Return (V, Key, reseed_counter).

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.1.2.4 Reseeding an HMAC_DRBG Instantiation. It supports [[10.1.2.4_Reseeding_an_HMAC_DRBG_Instantiation|10.1.2.4 Reseeding an HMAC_DRBG Instantiation]].

## Relations
- Parent: [[10.1.2.4_Reseeding_an_HMAC_DRBG_Instantiation|10.1.2.4 Reseeding an HMAC_DRBG Instantiation]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[10.1.2.4_Reseeding_an_HMAC_DRBG_Instantiation|10.1.2.4 Reseeding an HMAC_DRBG Instantiation]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[10.1.2.4_Reseeding_an_HMAC_DRBG_Instantiation|10.1.2.4 Reseeding an HMAC_DRBG Instantiation]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[10.1.2.4_Reseeding_an_HMAC_DRBG_Instantiation|10.1.2.4 Reseeding an HMAC_DRBG Instantiation]]

## Incoming edges
- [[10.1.2.4_Reseeding_an_HMAC_DRBG_Instantiation|10.1.2.4 Reseeding an HMAC_DRBG Instantiation]] -> `evidenced_by`
- [[10.1.2.4_Reseeding_an_HMAC_DRBG_Instantiation|10.1.2.4 Reseeding an HMAC_DRBG Instantiation]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
