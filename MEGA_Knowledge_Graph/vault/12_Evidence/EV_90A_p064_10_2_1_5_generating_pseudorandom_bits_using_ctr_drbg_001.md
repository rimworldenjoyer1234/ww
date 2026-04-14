---
id: evidence-sp90a-section-10-2-1-5-generating-pseudorandom-bits-using-ctr-drbg
title: EV_90A_p064_10_2_1_5_generating_pseudorandom_bits_using_ctr_drbg_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 64
page_end: 65
section_refs:
  - 10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG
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
  - 10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG
---

# EV_90A_p064_10_2_1_5_generating_pseudorandom_bits_using_ctr_drbg_001

## Evidence text
10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG

Notes for the generate function specified in Section 9.3: The generation of pseudorandom bits using a CTR_DRBG instantiation requires a call to the Generate_function specified in Section 9.3. Process step 8 of that function calls the generate algorithm specified in this section. The values for max_number_of_bits_per_request and max_additional_input_length, and blocklen are provided in Table 3 of Section 10.2.1. If the derivation function is not used, then the maximum allowed length of additional_input = seedlen. For this DRBG mechanism, there are two cases for the processing. For each case, let CTR_DRBG_Update be the function specified in Section 10.2.1.2, and let Block_Encrypt be the function specified in Section 10.3.3. The seed length (seedlen) and the value of reseed_interval are provided in Table 3 of Section 10.2.1. The value of ctr_len is known by an implementation.

10.2.1.5.1 Generating Pseudorandom Bits When a Derivation Function is Not Used

This method of generating bits is used when a derivation function is not used by an implementation. The following process or its equivalent shall be used as the generate algorithm for this DRBG mechanism (see step 8 of the generate process in Section 9.3.3): CTR_DRBG_Generate_algorithm (working_state, requested_number_of_bits, additional_input): 1. working_state: The current values for V, Key, and reseed_counter (see Section 10.2.1.1). 2. requested_number_of_bits: The number of pseudorandom bits to be returned to the generate function. 3. additional_input: The additional input string received from the consuming application. Note that the length of the additional_input string may be zero. Output: 1. status: The status returned from the function. The status will indicate SUCCESS, or indicate that a reseed is required before the requested pseudorandom bits can be generated. 2. returned_bits: The pseudorandom bits returned to the generate function. 3. working_state: Th

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG. It supports [[10.2.1.5_Generating_Pseudorandom_Bits_Using_CTR_DRBG|10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG]].

## Relations
- Parent: [[10.2.1.5_Generating_Pseudorandom_Bits_Using_CTR_DRBG|10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[10.2.1.5_Generating_Pseudorandom_Bits_Using_CTR_DRBG|10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[10.2.1.5_Generating_Pseudorandom_Bits_Using_CTR_DRBG|10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[10.2.1.5_Generating_Pseudorandom_Bits_Using_CTR_DRBG|10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG]]

## Incoming edges
- [[10.2.1.5_Generating_Pseudorandom_Bits_Using_CTR_DRBG|10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG]] -> `evidenced_by`
- [[10.2.1.5_Generating_Pseudorandom_Bits_Using_CTR_DRBG|10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
