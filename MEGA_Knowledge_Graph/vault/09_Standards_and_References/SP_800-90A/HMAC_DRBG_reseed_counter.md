---
id: sp90a-state_component-hmac-drbg-reseed-counter
title: HMAC_DRBG reseed_counter
type: state_component
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 52
page_end: 54
section_refs:
  - 10.1.2.1 HMAC_DRBG Internal State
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

# HMAC_DRBG reseed_counter

## Definition
10.1.2.1 HMAC_DRBG Internal State

The internal state for HMAC_DRBG consists of: 1. The working_state: a. The value V of outlen bits, which is updated each time another outlen bits of output are produced (where outlen is specified in Table 2 of Section 10.1). b. The outlen-bit Key, which is updated at least once each time that the DRBG mechanism

generates pseudorandom bits. Figure 9: HMAC_DRBG Generate Function c. A counter (reseed_counter) that indicates the number of requests for pseudorandom bits since instantiation or reseeding. 2. Administrative information: a. The security_strength of the DRBG instantiation. b. A prediction_resistance_flag that indicates whether or not a prediction resistance capability is required for the DRBG instantiation. The values of V and Key are the critical values of the internal state upon which the security of this DRBG mechanism depends (i.e., V and Key are the “secret values” of the internal state). 10.1.2.2 The HMAC_DRBG Update Function (Update)

The HMAC_DRBG_Update function updates the internal state of HMAC_DRBG using the provided_data. Note that for this DRBG mechanism, the HMAC_DRBG_Update function also Figure 10: HMAC_DRBG_Update Function serves as a derivation function for the instantiate and reseed functions. Let HMAC be the keyed hash function specified in [FIPS 198] using the hash function selected for the DRBG mechanism from Table 2 in Section 10.1. The following or an equivalent process shall be used as the HMAC_DRBG_Update function. HMAC_DRBG_Update (provided_data, K, V): 1. provided_data: The data to be used. 2. K: The current value of Key. 3. V: The current value of V. Output: 1. K: The new value for Key. 2. V: The new value for V.

HMAC_DRBG Update Process: 1. K = HMAC (K, V || 0x00 || provided_data). 2. V = HMAC (K, V). 3. If (provided_data = Null), then return K and V. 4. K = HMAC (K, V || 0x01 || provided_data). 5. V = HMAC (K, V). 6. Return (K, V).

## Role in Source Document
This state component is grounded in SP 800-90A Rev. 1 and traced to 10.1.2.1 HMAC_DRBG Internal State.

## Relations
- Parent: [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]], [[HMAC_DRBG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p052_hmac_drbg_reseed_counter_001]]

## Evidence
- Pages 52 to 54: 10.1.2.1 HMAC_DRBG Internal State The internal state for HMAC_DRBG consists of: 1. The working_state: a. The value V of outlen bits, which is updated each time another outlen bits of output are produced (where outlen is specified in Table 2 of Section 10.1). b. The outlen-bit Key, which is updated at least once each time that the DRBG mechanism generates pseudorandom bits. Figure 9: HMAC_DRBG Generate Function c. A counter (reseed_counter) that indicates the number of requests for pseudorandom bits since instantiation or reseeding. 2. Administrative information: a. The security_strength of...
- Evidence notes: [[EV_90A_p052_hmac_drbg_reseed_counter_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_90A_p052_hmac_drbg_reseed_counter_001]]
- `part_of` -> [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]]

## Incoming edges
- [[HMAC_DRBG]] -> `has_state_component`
- [[EV_90A_p052_hmac_drbg_reseed_counter_001]] -> `references`
