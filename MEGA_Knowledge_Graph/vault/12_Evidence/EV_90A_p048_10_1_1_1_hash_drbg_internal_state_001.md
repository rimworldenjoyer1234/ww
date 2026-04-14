---
id: evidence-sp90a-section-10-1-1-1-hash-drbg-internal-state
title: EV_90A_p048_10_1_1_1_hash_drbg_internal_state_001
type: evidence_chunk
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
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 10.1.1.1 Hash_DRBG Internal State
---

# EV_90A_p048_10_1_1_1_hash_drbg_internal_state_001

## Evidence text
10.1.1.1 Hash_DRBG Internal State

The internal_state for Hash_DRBG consists of: 1. The working_state: a. A value (V) of seedlen bits that is updated during each call to the DRBG. b. A constant (C) of seedlen bits that depends on the seed. c. A counter (reseed_counter) that indicates the number of requests for pseudorandom bits since new entropy_input was obtained during instantiation or reseeding.

2. Administrative information: a. The security_strength of the DRBG instantiation. b. A prediction_resistance_flag that indicates whether or not a prediction resistance capability is available for the DRBG instantiation. The values of V and C are the critical values of the internal state upon which the security of this DRBG mechanism depends (i.e., V and C are the “secret values” of the internal state).

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.1.1.1 Hash_DRBG Internal State. It supports [[10.1.1.1_Hash_DRBG_Internal_State|10.1.1.1 Hash_DRBG Internal State]].

## Relations
- Parent: [[10.1.1.1_Hash_DRBG_Internal_State|10.1.1.1 Hash_DRBG Internal State]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[10.1.1.1_Hash_DRBG_Internal_State|10.1.1.1 Hash_DRBG Internal State]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[10.1.1.1_Hash_DRBG_Internal_State|10.1.1.1 Hash_DRBG Internal State]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[10.1.1.1_Hash_DRBG_Internal_State|10.1.1.1 Hash_DRBG Internal State]]

## Incoming edges
- [[10.1.1.1_Hash_DRBG_Internal_State|10.1.1.1 Hash_DRBG Internal State]] -> `evidenced_by`
- [[10.1.1.1_Hash_DRBG_Internal_State|10.1.1.1 Hash_DRBG Internal State]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
