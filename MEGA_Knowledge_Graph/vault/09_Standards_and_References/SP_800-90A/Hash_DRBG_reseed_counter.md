---
id: sp90a-state_component-hash-drbg-reseed-counter
title: Hash_DRBG reseed_counter
type: state_component
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 48
page_end: 48
section_refs:
  - 10.1.1.1 Hash_DRBG Internal State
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

# Hash_DRBG reseed_counter

## Definition
10.1.1.1 Hash_DRBG Internal State

The internal_state for Hash_DRBG consists of: 1. The working_state: a. A value (V) of seedlen bits that is updated during each call to the DRBG. b. A constant (C) of seedlen bits that depends on the seed. c. A counter (reseed_counter) that indicates the number of requests for pseudorandom bits since new entropy_input was obtained during instantiation or reseeding.

2. Administrative information: a. The security_strength of the DRBG instantiation. b. A prediction_resistance_flag that indicates whether or not a prediction resistance capability is available for the DRBG instantiation. The values of V and C are the critical values of the internal state upon which the security of this DRBG mechanism depends (i.e., V and C are the “secret values” of the internal state).

## Role in Source Document
This state component is grounded in SP 800-90A Rev. 1 and traced to 10.1.1.1 Hash_DRBG Internal State.

## Relations
- Parent: [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]], [[Hash_DRBG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p048_hash_drbg_reseed_counter_001]]

## Evidence
- Pages 48 to 48: 10.1.1.1 Hash_DRBG Internal State The internal_state for Hash_DRBG consists of: 1. The working_state: a. A value (V) of seedlen bits that is updated during each call to the DRBG. b. A constant (C) of seedlen bits that depends on the seed. c. A counter (reseed_counter) that indicates the number of requests for pseudorandom bits since new entropy_input was obtained during instantiation or reseeding. 2. Administrative information: a. The security_strength of the DRBG instantiation. b. A prediction_resistance_flag that indicates whether or not a prediction resistance capability is available for...
- Evidence notes: [[EV_90A_p048_hash_drbg_reseed_counter_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_90A_p048_hash_drbg_reseed_counter_001]]
- `part_of` -> [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]]

## Incoming edges
- [[Hash_DRBG]] -> `has_state_component`
- [[EV_90A_p048_hash_drbg_reseed_counter_001]] -> `references`
