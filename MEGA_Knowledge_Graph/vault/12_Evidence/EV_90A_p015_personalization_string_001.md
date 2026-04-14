---
id: evidence-sp90a-input-personalization-string
title: EV_90A_p015_personalization_string_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 15
page_end: 15
section_refs:
  - 8.7.1 Personalization String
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
  - Personalization String
---

# EV_90A_p015_personalization_string_001

## Evidence text
8.7.1 Personalization String

A personalization string is an optional (but recommended) input to the instantiate function and is used to derive the seed (see Section 8.6.1). The personalization string may be obtained from inside or outside a cryptographic module, and may be an empty string. Note that a DRBG does not rely on a personalization string to provide entropy, even though entropy could be provided in the personalization string, and knowledge of the personalization string by an adversary does not degrade the security strength of a DRBG instantiation, as long as the entropy input is unknown. When used within a cryptographic module, a personalization string is not considered to be a critical security parameter. The personalization string may contain secret information, but shall not include secret information that requires protection at a higher security strength than the DRBG being instantiated will support. For example, a personalization string to be used to instantiate a DRBG at 112 bits of security strength shall not include information requiring 128 bits of protection. A given implementation of a DRBG may support the use of a personalization string, but is not required to do so. The intent of a personalization string is to introduce additional input into the instantiation of a DRBG. This personalization string might contain values unknown to an attacker, or values that tend to differentiate this DRBG instantiation from all others. Ideally, a personalization string will be set to some bitstring that is as unique as possible. Good sources for the personalization string contents include: - Application identifiers, - Special key values for this specific - Device serial numbers, DRBG instantiation, - User identification, - Protocol version identifiers, - Per-module or per-device values, - Random numbers, - Timestamps, - Nonces, and - Network addresses, - Outputs from other approved or non- approved random bit generators.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 8.7.1 Personalization String. It supports [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]].

## Relations
- Parent: [[8.7.1_Personalization_String|8.7.1 Personalization String]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]]

## Incoming edges
- [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]] -> `evidenced_by`
- [[8.7.1_Personalization_String|8.7.1 Personalization String]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
