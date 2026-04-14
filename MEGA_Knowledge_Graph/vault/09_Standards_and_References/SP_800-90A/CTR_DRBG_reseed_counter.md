---
id: sp90a-state_component-ctr-drbg-reseed-counter
title: CTR_DRBG reseed_counter
type: state_component
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 59
page_end: 60
section_refs:
  - 10.2.1.1 CTR_DRBG Internal State
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - state_component
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# CTR_DRBG reseed_counter

## Definition
10.2.1.1 CTR_DRBG Internal State

The internal state for the CTR_DRBG consists of: 1. The working_state: a. The value V of blocklen Figure 12: CTR-DRBG bits, which is updated each time another blocklen bits of output are produced. b. The keylen-bit Key, which is updated whenever a predetermined number of output blocks are generated. c. A counter (reseed_counter) that indicates the number of requests for pseudorandom bits since instantiation or reseeding. 2. Administrative information: a. The security_strength of the DRBG instantiation. b. A prediction_resistance_flag that indicates whether or not a prediction resistance capability is required for the DRBG instantiation. The values of V and Key are the critical values of the internal state upon which the security of this DRBG mechanism depends (i.e., V and Key are the “secret values” of the internal state). 10.2.1.2 The Update Function (CTR_DRBG_Update)

The CTR_DRBG_Update function updates the internal state of the CTR_DRBG using the provided_data. The values for blocklen, keylen and seedlen are provided in Table 3 of Section 10.2.1. The value of ctr_len is known by an implementation. The block cipher operation in step 2.2 of the CTR_DRBG_UPDATE process uses the selected block cipher algorithm. The specification of Block_Encrypt is discussed in Section 10.3.3. The following or an equivalent process shall be used as the CTR_DRBG_Update function. CTR_DRBG_Update (provided_data, Key, V): 1. provided_data: The data to be used. This must be exactly seedlen bits in length; this length is guaranteed by the construction of the provided_data in the instantiate, reseed and generate functions. 2. Key: The current value of Key. 3. V: The current value of V. Output: 1. K: The new value for Key. 2. V: The new value for V. CTR_DRBG_Update Process: 1. temp = Null. 2. While (len (temp) < seedlen) do

## Role in Source Document
This state component is grounded in SP 800-90A Rev. 1 and traced to 10.2.1.1 CTR_DRBG Internal State.

## Relations
- Parent: [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]], [[CTR_DRBG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p059_ctr_drbg_reseed_counter_001]]

## Evidence
- Pages 59 to 60: 10.2.1.1 CTR_DRBG Internal State The internal state for the CTR_DRBG consists of: 1. The working_state: a. The value V of blocklen Figure 12: CTR-DRBG bits, which is updated each time another blocklen bits of output are produced. b. The keylen-bit Key, which is updated whenever a predetermined number of output blocks are generated. c. A counter (reseed_counter) that indicates the number of requests for pseudorandom bits since instantiation or reseeding. 2. Administrative information: a. The security_strength of the DRBG instantiation. b. A prediction_resistance_flag that indicates whether o...
- Evidence notes: [[EV_90A_p059_ctr_drbg_reseed_counter_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_90A_p059_ctr_drbg_reseed_counter_001]]
- `part_of` -> [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]]

## Incoming edges
- [[CTR_DRBG]] -> `has_state_component`
- [[EV_90A_p059_ctr_drbg_reseed_counter_001]] -> `references`
