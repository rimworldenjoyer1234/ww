---
id: evidence-sp90a-section-10-2-1-3-instantiation-of-ctr-drbg
title: EV_90A_p061_10_2_1_3_instantiation_of_ctr_drbg_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 61
page_end: 62
section_refs:
  - 10.2.1.3 Instantiation of CTR_DRBG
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
  - 10.2.1.3 Instantiation of CTR_DRBG
---

# EV_90A_p061_10_2_1_3_instantiation_of_ctr_drbg_001

## Evidence text
10.2.1.3 Instantiation of CTR_DRBG

Notes for the instantiate function specified in Section 9.1: The instantiation of CTR_DRBG requires a call to the Instantiate_function specified in Section 9.1. Process step 9 of that function calls the instantiate algorithm specified in this section. The values of highest_supported_security_strength and min_length are provided in Table 3 of Section 10.2.1. The contents of the internal state are provided in Section 10.2.1.1. The instantiate algorithm: For this DRBG mechanism, there are two cases for processing. In each case, let CTR_DRBG_Update be the function specified in Section 10.2.1.2. The output block length (blocklen), key length (keylen), seed length (seedlen) and security_strengths for the block cipher algorithms are provided in Table 3 of Section 10.2.1. 10.2.1.3.1 Instantiation When a Derivation Function is Not Used

When instantiation is performed using this method, full-entropy input is required, and a nonce is not used. The following process or its equivalent shall be used as the instantiate algorithm for this DRBG mechanism: CTR_DRBG_Instantiate_algorithm (entropy_input, personalization_string, security_strength): 1. entropy_input: The string of bits obtained from the randomness source. 2. personalization_string: The personalization string received from the consuming application. Note that the length of the personalization_string may be zero. 3. security_strength: The security strength for the instantiation. This parameter is optional for CTR_DRBG. Output: 1. initial_working_state: The initial values for V, Key, and reseed_counter (see Section 10.2.1.1). CTR_DRBG Instantiate Process: 1. temp = len (personalization_string). Comment: Ensure that the length of the personalization_string is exactly seedlen bits. Note that in Section 9.1, processing step 3 obtained an entropy_input of seedlen bits using Table 3 to define the minimum and maximum lengths, which are both equal to seedlen bits. 2. If (temp < seedlen), then p

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.2.1.3 Instantiation of CTR_DRBG. It supports [[10.2.1.3_Instantiation_of_CTR_DRBG|10.2.1.3 Instantiation of CTR_DRBG]].

## Relations
- Parent: [[10.2.1.3_Instantiation_of_CTR_DRBG|10.2.1.3 Instantiation of CTR_DRBG]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[10.2.1.3_Instantiation_of_CTR_DRBG|10.2.1.3 Instantiation of CTR_DRBG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[10.2.1.3_Instantiation_of_CTR_DRBG|10.2.1.3 Instantiation of CTR_DRBG]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[10.2.1.3_Instantiation_of_CTR_DRBG|10.2.1.3 Instantiation of CTR_DRBG]]

## Incoming edges
- [[10.2.1.3_Instantiation_of_CTR_DRBG|10.2.1.3 Instantiation of CTR_DRBG]] -> `evidenced_by`
- [[10.2.1.3_Instantiation_of_CTR_DRBG|10.2.1.3 Instantiation of CTR_DRBG]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
