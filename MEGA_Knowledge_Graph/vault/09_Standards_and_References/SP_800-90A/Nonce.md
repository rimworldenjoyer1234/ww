---
id: sp90a-input-nonce
title: Nonce
type: input
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 15
page_end: 15
section_refs:
  - 8.6.7 Nonce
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

# Nonce

## Input description
8.6.7 Nonce

A nonce may be required in the construction of a seed during instantiation in order to provide a security cushion to block certain attacks. The nonce shall be either: a. A value with at least (security_strength/2) bits of entropy, or b. A value that is expected to repeat no more often than a (security_strength/2)-bit random string would be expected to repeat. Each nonce shall be unique to the cryptographic module in which instantiation is performed, but need not be secret. When used, the nonce shall be considered to be a critical security parameter. A nonce may be composed of one (or more) of the following components (other components may also be appropriate): 1. A random value that is generated anew for each nonce, using an approved random bit generator. 2. A timestamp of sufficient resolution (detail) so that it is different each time it is used. 3. A monotonically increasing sequence number, or 4. A combination of a timestamp and a monotonically increasing sequence number, such that the sequence number is reset when and only when the timestamp changes. For example, a timestamp may show the date but not the time of day, so a sequence number is appended that will not repeat during a particular day. For case 1 above, the random value could be acquired from the same source and at the same time as the entropy input. In this case, the seed could be considered to be constructed from an “extra strong” entropy input and the optional personalization string, where the entropy for the entropy input is equal to or greater than (3/2 security_strength) bits. For case 2 above, the timestamp must be trusted. A trusted timestamp is generated and signed by an entity that is trusted to provide accurate time information. The nonce provides greater assurance that the DRBG provides security_strength bits of security to the consuming application. If a DRBG were instantiated many times without a nonce, a compromise could become more likely. In some consuming applications, a single DRBG compromise could reveal long-term secrets (e.g., a compromise of the DSA per-message secret could reveal the signing key). A nonce shall be generated within a cryptographic module boundary. This requirement does not preclude the generation of the nonce within a cryptographic module that is different from the cryptographic boundary containing the DRBG function with which the nonce is used (e.g., the cryptographic module boundary containing an instantiate function). However, in this scenario, there needs to be a secure channel to transport the nonce between the cryptographic-module boundaries. See the discussion of distributed DRBGs in Section 8.5 and distributed RBGs in [SP 800-90C].

## Role in Source Document
This input is grounded in SP 800-90A Rev. 1 and traced to 8.6.7 Nonce.

## Relations
- Parent: [[DRBG_Mechanism|DRBG Mechanism]], [[09_Standards_and_References/SP_800-90A/Seed_Material|Seed Material]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRBG_Mechanism|DRBG Mechanism]]
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p015_nonce_001]]

## Evidence
- Pages 15 to 15: 8.6.7 Nonce A nonce may be required in the construction of a seed during instantiation in order to provide a security cushion to block certain attacks. The nonce shall be either: a. A value with at least (security_strength/2) bits of entropy, or b. A value that is expected to repeat no more often than a (security_strength/2)-bit random string would be expected to repeat. Each nonce shall be unique to the cryptographic module in which instantiation is performed, but need not be secret. When used, the nonce shall be considered to be a critical security parameter. A nonce may be composed of on...
- Evidence notes: [[EV_90A_p015_nonce_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[8.6.7_Nonce|8.6.7 Nonce]]
- `evidenced_by` -> [[EV_90A_p015_nonce_001]]

## Incoming edges
- [[8.6.7_Nonce|8.6.7 Nonce]] -> `defines`
- [[DRBG_Mechanism|DRBG Mechanism]] -> `has_input`
- [[09_Standards_and_References/SP_800-90A/Seed_Material|Seed Material]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/Seed|Seed]] -> `may_depend_on`
- [[EV_90A_p015_nonce_001]] -> `references`
- [[Figure_1_DRBG_Functional_Model|Figure 1. DRBG Functional Model]] -> `summarizes`
- [[Figure_5_Seed_Construction_for_Instantiation|Figure 5. Seed Construction for Instantiation]] -> `summarizes`
