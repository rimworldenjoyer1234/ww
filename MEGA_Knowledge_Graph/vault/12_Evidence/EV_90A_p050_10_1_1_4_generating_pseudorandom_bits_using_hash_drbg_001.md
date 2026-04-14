---
id: evidence-sp90a-section-10-1-1-4-generating-pseudorandom-bits-using-hash-drbg
title: EV_90A_p050_10_1_1_4_generating_pseudorandom_bits_using_hash_drbg_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 50
page_end: 51
section_refs:
  - 10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG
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
  - 10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG
---

# EV_90A_p050_10_1_1_4_generating_pseudorandom_bits_using_hash_drbg_001

## Evidence text
10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG

Notes for the generate function specified in Section 9.3: The generation of pseudorandom bits using a Hash_DRBG instantiation requires a call to the generate function specified in Section 9.3. Process step 8 of that function calls the generate algorithm specified in this section. The values for max_number_of_bits_per_request and outlen are provided in Table 2 of Section 10.1. The generate algorithm: Let Hash be the selected hash function. The seed length (seedlen) and the maximum interval between reseeding (reseed_interval) are provided in Table 2 of Section 10.1. Note that for this DRBG mechanism, the reseed counter is used to update the value of V, as well as to count the number of generation requests. The following process or its equivalent shall be used as the generate algorithm for this DRBG mechanism (see step 8 of the generate process in Section 9.3): Hash_DRBG_Generate_algorithm (working_state, requested_number_of_bits, additional_input): 1. working_state: The current values for V, C, and reseed_counter (see Section 10.1.1.1). 2. requested_number_of_bits: The number of pseudorandom bits to be returned to the generate function. 3. additional_input: The additional input string received from the consuming application. Note that the length of the additional_input string may be zero. Output: 1. status: The status returned from the function. The status will indicate SUCCESS, or indicate that a reseed is required before the requested pseudorandom bits can be generated. 2. returned_bits: The pseudorandom bits to be returned to the generate function. 3. new_working_state: The new values for V, C, and reseed_counter. Hash_DRBG_Generate Process: 1. If reseed_counter > reseed_interval, then return an indication that a reseed is required. 2. If (additional_input ≠ Null), then do 2.1 w = Hash (0x02 || V || additional_input). 2.2 V = (V + w) mod 2seedlen. 3. (returned_bits) = Hashgen (requested_number_of_bits, V). 4. H

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG. It supports [[10.1.1.4_Generating_Pseudorandom_Bits_Using_Hash_DRBG|10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG]].

## Relations
- Parent: [[10.1.1.4_Generating_Pseudorandom_Bits_Using_Hash_DRBG|10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[10.1.1.4_Generating_Pseudorandom_Bits_Using_Hash_DRBG|10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[10.1.1.4_Generating_Pseudorandom_Bits_Using_Hash_DRBG|10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[10.1.1.4_Generating_Pseudorandom_Bits_Using_Hash_DRBG|10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG]]

## Incoming edges
- [[10.1.1.4_Generating_Pseudorandom_Bits_Using_Hash_DRBG|10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG]] -> `evidenced_by`
- [[10.1.1.4_Generating_Pseudorandom_Bits_Using_Hash_DRBG|10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
