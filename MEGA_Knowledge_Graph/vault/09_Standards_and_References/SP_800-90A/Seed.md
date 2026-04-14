---
id: sp90a-concept-seed
title: Seed
type: concept
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 8
page_end: 8
section_refs:
  - 8.6 Seeds
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Seed

## Definition
8.6 Seeds

When a DRBG is used to generate pseudorandom bits, a seed shall be acquired prior to the generation of output bits by the DRBG. The seed is used to instantiate the DRBG and determine the initial internal state that is used when calling the DRBG to obtain the first output bits. Reseeding is a means of restoring the secrecy of the output of the DRBG if a seed or the internal state becomes known. Periodic reseeding is a good way of addressing the threat of either the DRBG seed, entropy input or working state being compromised over time. In some implementations (e.g., smartcards), an adequate reseeding process may not be possible. In these cases, the best policy might be to replace the DRBG, obtaining a new seed in the process (e.g., obtain a new smart card). The seed and its use by a DRBG mechanism shall be generated and handled as specified in the following subsections. 8.6.1 Seed Construction for Instantiation

Figure 5 depicts the seed-construction process for instantiation. The seed material used to determine a seed for instantiation consists of entropy input from a randomness source, a nonce and an optional (but recommended) personalization string. Entropy input shall always be used in the construction of a seed; requirements for the entropy input are discussed in Section 8.6.3. Except for the case noted below, a nonce shall be used; requirements for the nonce are discussed in Section 8.6.7. A Figure 5: Seed Construction for Instantiation personalization string should also be used; requirements for the personalization string are discussed in Section 8.7.1. Depending on the DRBG mechanism and the randomness source, a derivation function may be required to derive a seed from the seed material. However, in certain circumstances, the CTR_DRBG mechanism based on block cipher algorithms (see Section 10.2) may be implemented without a derivation function. When implemented in this manner, a (separate) nonce (as shown in Figure 5) is not used. Note, however, that the personalization string could contain a nonce, if desired. 8.6.2 Seed Construction for Reseeding

Figure 6 depicts the seed construction process for reseeding an instantiation. The seed material for reseeding consists of a value that is carried in the internal state3, new entropy input and, optionally, additional input. The internal state value and the entropy input are required; requirements for the entropy input are discussed in Section 8.6.3. Requirements for Figure 6: Seed Construction for Reseeding the additional input are discussed in Section 8.7.2. As in Section 8.6.1, a derivation function may be required for reseeding.

8.6.3 Entropy Requirements for the Entropy Input

The entropy input shall have entropy that is equal to or greater than the security strength of the instantiation. Additional entropy may be provided in the nonce or the optional personalization string during instantiation, or in the additional input during reseeding and generation, but this is not required

## Role in Source Document
This concept is grounded in SP 800-90A Rev. 1 and traced to 8.6 Seeds.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]], [[09_Standards_and_References/SP_800-90A/Seed_Material|Seed Material]], [[Entropy_Input|Entropy Input]], [[Nonce]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p008_seed_001]]

## Evidence
- Pages 8 to 8: 8.6 Seeds When a DRBG is used to generate pseudorandom bits, a seed shall be acquired prior to the generation of output bits by the DRBG. The seed is used to instantiate the DRBG and determine the initial internal state that is used when calling the DRBG to obtain the first output bits. Reseeding is a means of restoring the secrecy of the output of the DRBG if a seed or the internal state becomes known. Periodic reseeding is a good way of addressing the threat of either the DRBG seed, entropy input or working state being compromised over time. In some implementations (e.g., smartcards), an...
- Evidence notes: [[EV_90A_p008_seed_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `depends_on` -> [[Entropy_Input|Entropy Input]]
- `depends_on` -> [[09_Standards_and_References/SP_800-90A/Seed_Material|Seed Material]]
- `described_in` -> [[8.6_Seeds|8.6 Seeds]]
- `evidenced_by` -> [[EV_90A_p008_seed_001]]
- `may_depend_on` -> [[Nonce]]
- `may_depend_on` -> [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]]

## Incoming edges
- [[8.6_Seeds|8.6 Seeds]] -> `defines`
- [[EV_90A_p008_seed_001]] -> `references`
- [[03_Concepts/Seed_Material|Seed Material]] -> `related_to`
- [[Figure_2_DRBG_Instantiation|Figure 2. DRBG Instantiation]] -> `summarizes`
