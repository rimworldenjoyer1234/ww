---
id: sp90a-input-personalization-string
title: Personalization String
type: input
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
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Personalization String

## Input description
8.7.1 Personalization String

A personalization string is an optional (but recommended) input to the instantiate function and is used to derive the seed (see Section 8.6.1). The personalization string may be obtained from inside or outside a cryptographic module, and may be an empty string. Note that a DRBG does not rely on a personalization string to provide entropy, even though entropy could be provided in the personalization string, and knowledge of the personalization string by an adversary does not degrade the security strength of a DRBG instantiation, as long as the entropy input is unknown. When used within a cryptographic module, a personalization string is not considered to be a critical security parameter. The personalization string may contain secret information, but shall not include secret information that requires protection at a higher security strength than the DRBG being instantiated will support. For example, a personalization string to be used to instantiate a DRBG at 112 bits of security strength shall not include information requiring 128 bits of protection. A given implementation of a DRBG may support the use of a personalization string, but is not required to do so. The intent of a personalization string is to introduce additional input into the instantiation of a DRBG. This personalization string might contain values unknown to an attacker, or values that tend to differentiate this DRBG instantiation from all others. Ideally, a personalization string will be set to some bitstring that is as unique as possible. Good sources for the personalization string contents include: - Application identifiers, - Special key values for this specific - Device serial numbers, DRBG instantiation, - User identification, - Protocol version identifiers, - Per-module or per-device values, - Random numbers, - Timestamps, - Nonces, and - Network addresses, - Outputs from other approved or non- approved random bit generators.

## Role in Source Document
This input is grounded in SP 800-90A Rev. 1 and traced to 8.7.1 Personalization String.

## Relations
- Parent: [[DRBG_Mechanism|DRBG Mechanism]], [[09_Standards_and_References/SP_800-90A/Seed_Material|Seed Material]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRBG_Mechanism|DRBG Mechanism]]
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p015_personalization_string_001]]

## Evidence
- Pages 15 to 15: 8.7.1 Personalization String A personalization string is an optional (but recommended) input to the instantiate function and is used to derive the seed (see Section 8.6.1). The personalization string may be obtained from inside or outside a cryptographic module, and may be an empty string. Note that a DRBG does not rely on a personalization string to provide entropy, even though entropy could be provided in the personalization string, and knowledge of the personalization string by an adversary does not degrade the security strength of a DRBG instantiation, as long as the entropy input is un...
- Evidence notes: [[EV_90A_p015_personalization_string_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[8.7.1_Personalization_String|8.7.1 Personalization String]]
- `evidenced_by` -> [[EV_90A_p015_personalization_string_001]]

## Incoming edges
- [[8.7.1_Personalization_String|8.7.1 Personalization String]] -> `defines`
- [[DRBG_Mechanism|DRBG Mechanism]] -> `has_input`
- [[09_Standards_and_References/SP_800-90A/Seed_Material|Seed Material]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/Seed|Seed]] -> `may_depend_on`
- [[EV_90A_p015_personalization_string_001]] -> `references`
- [[Figure_1_DRBG_Functional_Model|Figure 1. DRBG Functional Model]] -> `summarizes`
- [[Figure_5_Seed_Construction_for_Instantiation|Figure 5. Seed Construction for Instantiation]] -> `summarizes`
