---
id: evidence-sp90a-section-10-1-1-3-reseeding-a-hash-drbg-instantiation
title: EV_90A_p049_10_1_1_3_reseeding_a_hash_drbg_instantiation_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 49
page_end: 50
section_refs:
  - 10.1.1.3 Reseeding a Hash_DRBG Instantiation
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
  - 10.1.1.3 Reseeding a Hash_DRBG Instantiation
---

# EV_90A_p049_10_1_1_3_reseeding_a_hash_drbg_instantiation_001

## Evidence text
10.1.1.3 Reseeding a Hash_DRBG Instantiation

Notes for the reseed function specified in Section 9.2: The reseeding of a Hash_DRBG instantiation requires a call to the Reseed_function specified in Section 9.2. Process step 6 of that function calls the reseed algorithm specified in this section. The values for min_length are provided in Table 2 of Section 10.1. The reseed algorithm: Let Hash_df be the hash derivation function specified in Section 10.3.1 using the selected hash function. The value for seedlen is provided in Table 2 of Section 10.1. The following process or its equivalent shall be used as the reseed algorithm for this DRBG mechanism (see step 6 of the reseed process in Section 9.2): Hash_DRBG_Reseed_algorithm (working_state, entropy_input, additional_input): 1. working_state: The current values for V, C, and reseed_counter (see Section 10.1.1.1). 2. entropy_input: The string of bits obtained from the randomness source. 3. additional_input: The additional input string received from the consuming application. Note that the length of the additional_input string may be zero. Output: 1. new_working_state: The new values for V, C, and reseed counter.

Hash_DRBG Reseed Process: 1. seed_material = 0x01 || V || entropy_input || additional_input. 2. seed = Hash_df (seed_material, seedlen). 3. V = seed. 4. C = Hash_df ((0x00 || V), seedlen). Comment: Preceed with a byte of all zeros. 5. reseed_counter = 1. 6. Return (V, C, and reseed_counter).

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.1.1.3 Reseeding a Hash_DRBG Instantiation. It supports [[10.1.1.3_Reseeding_a_Hash_DRBG_Instantiation|10.1.1.3 Reseeding a Hash_DRBG Instantiation]].

## Relations
- Parent: [[10.1.1.3_Reseeding_a_Hash_DRBG_Instantiation|10.1.1.3 Reseeding a Hash_DRBG Instantiation]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[10.1.1.3_Reseeding_a_Hash_DRBG_Instantiation|10.1.1.3 Reseeding a Hash_DRBG Instantiation]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[10.1.1.3_Reseeding_a_Hash_DRBG_Instantiation|10.1.1.3 Reseeding a Hash_DRBG Instantiation]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[10.1.1.3_Reseeding_a_Hash_DRBG_Instantiation|10.1.1.3 Reseeding a Hash_DRBG Instantiation]]

## Incoming edges
- [[10.1.1.3_Reseeding_a_Hash_DRBG_Instantiation|10.1.1.3 Reseeding a Hash_DRBG Instantiation]] -> `evidenced_by`
- [[10.1.1.3_Reseeding_a_Hash_DRBG_Instantiation|10.1.1.3 Reseeding a Hash_DRBG Instantiation]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
