---
id: evidence-sp90a-mechanism-hash-drbg
title: EV_90A_p008_hash_drbg_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 8
page_end: 8
section_refs:
  - 10.1.1 Hash_DRBG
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
  - Hash_DRBG
---

# EV_90A_p008_hash_drbg_001

## Evidence text
10.1.1 Hash_DRBG

Figure 8 presents the normal operation of the Hash_DRBG generate algorithm. The Hash_DRBG requires the use of a hash function during the instantiate, reseed and generate functions; the same hash function shall be used throughout a Hash_DRBG instantiation. Hash_DRBG uses the derivation function specified in Section 10.3.1 during instantiation and reseeding. The security strength of the hash function to be used shall meet or exceed the desired security strength required by the consuming application for DRBG output (see [SP 800-57]). 10.1.1.1 Hash_DRBG Internal State

The internal_state for Hash_DRBG consists of: 1. The working_state: a. A value (V) of seedlen bits that is updated during each call to the DRBG. b. A constant (C) of seedlen bits that depends on the seed. c. A counter (reseed_counter) that indicates the number of requests for pseudorandom bits since new entropy_input was obtained during instantiation or reseeding.

2. Administrative information: a. The security_strength of the DRBG instantiation. b. A prediction_resistance_flag that indicates whether or not a prediction resistance capability is available for the DRBG instantiation. The values of V and C are the critical values of the internal state upon which the security of this DRBG mechanism depends (i.e., V and C are the “secret values” of the internal state). 10.1.1.2 Instantiation of Hash_DRBG Figure 8: Hash_DRBG

Notes for the instantiate function specified in Section 9.1: The instantiation of Hash_DRBG requires a call to the Instantiate_function specified in Section 9.1. Process step 9 of that function calls the instantiate algorithm in this section. The values of highest_supported_security_strength and min_length are provided in Table 2 of Section 10.1. The contents of the internal state are provided in Section 10.1.1.1. The instantiate algorithm: Let Hash_df be the hash derivation function specified in Section 10.3.1 using the selected hash function. The output block length (ou

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.1.1 Hash_DRBG. It supports [[Hash_DRBG]].

## Relations
- Parent: [[10.1.1_Hash_DRBG|10.1.1 Hash_DRBG]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[Hash_DRBG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Hash_DRBG]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Hash_DRBG]]

## Incoming edges
- [[Hash_DRBG]] -> `evidenced_by`
- [[10.1.1_Hash_DRBG|10.1.1 Hash_DRBG]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
