---
id: sp90a-concept-seed-material
title: Seed Material
type: concept
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 27
page_end: 27
section_refs:
  - 8.6.1 Seed Construction for Instantiation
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

# Seed Material

## Definition
8.6.1 Seed Construction for Instantiation

Figure 5 depicts the seed-construction process for instantiation. The seed material used to determine a seed for instantiation consists of entropy input from a randomness source, a nonce and an optional (but recommended) personalization string. Entropy input shall always be used in the construction of a seed; requirements for the entropy input are discussed in Section 8.6.3. Except for the case noted below, a nonce shall be used; requirements for the nonce are discussed in Section 8.6.7. A Figure 5: Seed Construction for Instantiation personalization string should also be used; requirements for the personalization string are discussed in Section 8.7.1. Depending on the DRBG mechanism and the randomness source, a derivation function may be required to derive a seed from the seed material. However, in certain circumstances, the CTR_DRBG mechanism based on block cipher algorithms (see Section 10.2) may be implemented without a derivation function. When implemented in this manner, a (separate) nonce (as shown in Figure 5) is not used. Note, however, that the personalization string could contain a nonce, if desired.

## Role in Source Document
This concept is grounded in SP 800-90A Rev. 1 and traced to 8.6.1 Seed Construction for Instantiation.

## Relations
- Parent: None recorded.
- Children: [[Entropy_Input|Entropy Input]], [[Nonce]], [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p027_seed_material_001]]

## Evidence
- Pages 27 to 27: 8.6.1 Seed Construction for Instantiation Figure 5 depicts the seed-construction process for instantiation. The seed material used to determine a seed for instantiation consists of entropy input from a randomness source, a nonce and an optional (but recommended) personalization string. Entropy input shall always be used in the construction of a seed; requirements for the entropy input are discussed in Section 8.6.3. Except for the case noted below, a nonce shall be used; requirements for the nonce are discussed in Section 8.6.7. A Figure 5: Seed Construction for Instantiation personalizatio...
- Evidence notes: [[EV_90A_p027_seed_material_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[8.6.1_Seed_Construction_for_Instantiation|8.6.1 Seed Construction for Instantiation]]
- `evidenced_by` -> [[EV_90A_p027_seed_material_001]]
- `includes` -> [[Entropy_Input|Entropy Input]]
- `includes` -> [[Nonce]]
- `includes` -> [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]]

## Incoming edges
- [[8.6.1_Seed_Construction_for_Instantiation|8.6.1 Seed Construction for Instantiation]] -> `defines`
- [[09_Standards_and_References/SP_800-90A/Seed|Seed]] -> `depends_on`
- [[EV_90A_p027_seed_material_001]] -> `references`
- [[03_Concepts/Seed_Material|Seed Material]] -> `related_to`
- [[Figure_2_DRBG_Instantiation|Figure 2. DRBG Instantiation]] -> `summarizes`
- [[Figure_5_Seed_Construction_for_Instantiation|Figure 5. Seed Construction for Instantiation]] -> `summarizes`
- [[Figure_6_Seed_Construction_for_Reseeding|Figure 6. Seed Construction for Reseeding]] -> `summarizes`
