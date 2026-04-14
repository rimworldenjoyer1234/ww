---
id: evidence-sp90a-section-10-1-drbg-mechanisms-based-on-hash-functions
title: EV_90A_p046_10_1_drbg_mechanisms_based_on_hash_functions_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 46
page_end: 56
section_refs:
  - 10.1 DRBG Mechanisms Based on Hash Functions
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
  - 10.1 DRBG Mechanisms Based on Hash Functions
---

# EV_90A_p046_10_1_drbg_mechanisms_based_on_hash_functions_001

## Evidence text
10.1 DRBG Mechanisms Based on Hash Functions

A DRBG mechanism may be based on a hash function that is one-way. The hash-based DRBG mechanisms specified in this Recommendation have been designed to use any approved hash function and may be used by consuming applications requiring various security strengths, providing that the appropriate hash function is used and sufficient entropy is obtained for the seed. The following are provided as DRBG mechanisms based on hash functions: 1. The Hash_DRBG specified in Section 10.1.1. 2. The HMAC_DRBG specified in Section 10.1.2. The maximum security strength that can be supported by each DRBG based on a hash function is the security strength of the hash function for pre-image resistance; these security strengths are provided in [SP 800-107]. [SP 800-57] identifies hash functions that can be used to support a required security strength. This Recommendation supports only four security strengths: 112, 128, 192, and 256 bits. Table 2 specifies the values that shall be used for the function envelopes6 and DRBG algorithm for each approved hash function.

6 Discussed in Section 9. Table 2: Definitions for Hash-Based DRBG Mechanisms

SHA-1 SHA-224 SHA-256 SHA-384 SHA-512 and SHA- and 512/224 SHA- 512/256 Supported security strengths See [SP 800-57] highest_supported_security_strength See [SP 800-57] Output Block Length (outlen) 160 224 256 384 512 Required minimum entropy for security_strength instantiate and reseed Minimum entropy input length security_strength (min_length) Maximum entropy input length 235 bits (max_ length) Seed length (seedlen) for 440 440 440 888 888 Hash_DRBG Maximum personalization string 235 bits length (max_personalization_string_length) Maximum additional_input length 235 bits (max_additional_input_length) max_number_of_bits_per_request 219 bits Maximum number of requests 248 between reseeds (reseed_interval)

Note that since SHA-224 is based on SHA-256, there is no efficiency benefit when using SHA- 224, rath

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.1 DRBG Mechanisms Based on Hash Functions. It supports [[10.1_DRBG_Mechanisms_Based_on_Hash_Functions|10.1 DRBG Mechanisms Based on Hash Functions]].

## Relations
- Parent: [[10.1_DRBG_Mechanisms_Based_on_Hash_Functions|10.1 DRBG Mechanisms Based on Hash Functions]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[10.1_DRBG_Mechanisms_Based_on_Hash_Functions|10.1 DRBG Mechanisms Based on Hash Functions]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[10.1_DRBG_Mechanisms_Based_on_Hash_Functions|10.1 DRBG Mechanisms Based on Hash Functions]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[10.1_DRBG_Mechanisms_Based_on_Hash_Functions|10.1 DRBG Mechanisms Based on Hash Functions]]

## Incoming edges
- [[10.1_DRBG_Mechanisms_Based_on_Hash_Functions|10.1 DRBG Mechanisms Based on Hash Functions]] -> `evidenced_by`
- [[10.1_DRBG_Mechanisms_Based_on_Hash_Functions|10.1 DRBG Mechanisms Based on Hash Functions]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
