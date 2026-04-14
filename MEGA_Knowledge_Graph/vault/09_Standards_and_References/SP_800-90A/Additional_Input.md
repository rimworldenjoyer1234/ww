---
id: sp90a-input-additional-input
title: Additional Input
type: input
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 20
page_end: 20
section_refs:
  - 8.7.2 Additional Input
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

# Additional Input

## Input description
8.7.2 Additional Input

Additional input may optionally be provided to the reseed and generate functions during requests. The additional input may be obtained from inside or outside a cryptographic module, and may include secret or public information. Note that a DRBG does not rely on additional input to provide entropy, even though entropy could be provided in the additional input, and knowledge of the additional input by an adversary does not degrade the security strength of a DRBG. However, if the additional input contains secret/private information (e.g., a social security number), that information shall not require protection at a higher security strength than the security strength supported by the DRBG. A given implementation of a DRBG may include the additional input, but is not required to do so. When used within a cryptographic module, the additional input used in DRBG requests is not considered to be a critical security parameter unless any secret information included in the additional input qualifies as a critical security parameter. Additional input is optional for both the DRBG and the consuming application, and the ability to enter additional input may or may not be included in an implementation. The value of the additional input may be either secret or publicly known; its value is arbitrary, although its length may be restricted, depending on the implementation and the DRBG mechanism. The use of additional input may be a means of providing more entropy for the DRBG internal state that will increase assurance that the entropy requirements are met. If the additional input is kept secret and has sufficient entropy, the input can provide more assurance when recovering from the compromise of the entropy input, the seed or one or more DRBG internal states.

## Role in Source Document
This input is grounded in SP 800-90A Rev. 1 and traced to 8.7.2 Additional Input.

## Relations
- Parent: [[DRBG_Mechanism|DRBG Mechanism]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRBG_Mechanism|DRBG Mechanism]]
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p020_additional_input_001]]

## Evidence
- Pages 20 to 20: 8.7.2 Additional Input Additional input may optionally be provided to the reseed and generate functions during requests. The additional input may be obtained from inside or outside a cryptographic module, and may include secret or public information. Note that a DRBG does not rely on additional input to provide entropy, even though entropy could be provided in the additional input, and knowledge of the additional input by an adversary does not degrade the security strength of a DRBG. However, if the additional input contains secret/private information (e.g., a social security number), that...
- Evidence notes: [[EV_90A_p020_additional_input_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[8.7.2_Additional_Input|8.7.2 Additional Input]]
- `evidenced_by` -> [[EV_90A_p020_additional_input_001]]

## Incoming edges
- [[8.7.2_Additional_Input|8.7.2 Additional Input]] -> `defines`
- [[DRBG_Mechanism|DRBG Mechanism]] -> `has_input`
- [[03_Concepts/Additional_Input|Additional Input]] -> `maps_to`
- [[EV_90A_p020_additional_input_001]] -> `references`
- [[Figure_1_DRBG_Functional_Model|Figure 1. DRBG Functional Model]] -> `summarizes`
- [[Figure_6_Seed_Construction_for_Reseeding|Figure 6. Seed Construction for Reseeding]] -> `summarizes`
- [[Reseed_Function|Reseed Function]] -> `uses`
