---
id: req-nptrng-02
title: NPTRNG.02
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 84
page_end: 85
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.1 DESIGN REVIEW
  - 4.4.1.1.2 Entropy Pool
requirement_ids: []
task_ids: []
test_ids:
  - CCN-NPTRNG-DESIGN/EntropyPool
note_ids:
  - Note 53
  - Note 54
  - Note 55
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# NPTRNG.02

## Normative text
- The TOE shall [NPTRNG.02]: - Implement an entropy pool and an entropy counter that tracks the estimated amount of entropy currently stored in the entropy pool. - Comply with the specific notes listed in the table below:

Entropy Pool CCN Class Notes Note 53 CCN-NPTRNG Note 54 Note 55

Table 23. Entropy Pool – Notes

Note 53 [Entropy Counter]

The entropy counter, which can be implicit or explicit, shall comply with the following conditions: - It shall be initialized to zero. - It shall be incremented by the estimated amount of entropy contributed by each block of raw random numbers mixed into the entropy pool. - It shall be decremented by the number of bits extracted from the pool as internal random numbers. - Its updates shall be consistent with the behavior of the mixing function. - Its value shall never exceed the maximum amount of entropy that the pool can store, determined by the data size of the entropy pool. - Most importantly, the TOE shall never output more internal random number bits than indicated by the current value of the entropy counter. Note: Any entropy estimation for the raw random numbers shall be derived from structured heuristic analysis of the noise sources, that have been successfully verified by the CCN-NPTRNG-ENTROPY/HeuristicAnalysis evaluation test. Note 54 [Mixing Entropy]

The entropy pool of the NPTRNG may either coincide with the internal state of the DRNG post-processing component or consist of a separate component. - If the entropy pool coincides with the internal state of the DRNG, the NPTRNG behaves as a DRNG that is periodically reseeded (in a way that ensures that the required entropy threshold is maintained) with raw random numbers. In this case, the intermediate random numbers coincide with the raw random numbers, and the mixing function shall be functionally equivalent to the seed and reseed procedures. - If the entropy pool is a separate component, it shall input the intermediate random numbers into the DRNG component through reseeding. In this case, the mixing function used to incorporate the raw random numbers into the entropy pool shall be cryptographic.

Note 55 [NTG.1.4]

At startup, the NPTRNG shall not generate any internal random numbers until the following condition has been met: the entropy pool has collected at least 240 bits of min-entropy from at least two different noise sources each. Both noise sources shall rely on different principles to provide randomness. Viewed as a DRNG, the NPTRNG shall be seeded using 240 bits of min-entropy from each of the two noise sources. If the entropy pool is separate from the DRNG’s internal state, the DRNG shall be (re)seeded after this condition has been fulfilled before any internal random number is output. Note1: NPTRNGs often derive randomness from the timing of events. Different types of events (such as user interactions, incoming network packets, or system-level events) can be considered distinct non-physical noise sources, even if they share the same sampling mechanism (e.g., interrupt timestamps). Note2: Any entropy estimation for the raw random numbers shall be derived from structured heuristic analysis of the noise sources, that have been successfully verified by the CCN-NPTRNG-ENTROPY/HeuristicAnalysis evaluation test.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.2 Entropy Pool. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]], [[CCN-NPTRNG-DESIGN]], [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]], [[CCN-NPTRNG-DESIGN]], [[CCN-NPTRNG]], [[I_IMP_NP]], [[I_TDS_NP]]
- Inputs: [[I_IMP_NP]], [[I_TDS_NP]]
- Tasks: None recorded.
- Tests: [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]]
- Standards: None recorded.
- Evidence: [[EV_p084_nptrng_02_001]]

## Evidence
- Pages 84 to 85: - The TOE shall [NPTRNG.02]: - Implement an entropy pool and an entropy counter that tracks the estimated amount of entropy currently stored in the entropy pool. - Comply with the specific notes listed in the table below: Entropy Pool CCN Class Notes Note 53 CCN-NPTRNG Note 54 Note 55 Table 23. Entropy Pool – Notes Note 53 [Entropy Counter] The entropy counter, which can be implicit or explicit, shall comply with the following conditions: - It shall be initialized to zero. - It shall be incremented by the estimated amount of entropy contributed by each block of raw random numbers mixed into...
- Evidence notes: [[EV_p084_nptrng_02_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_53_Entropy_Counter|Note 53 [Entropy Counter]]]
- `constrained_by` -> [[Note_54_Mixing_Entropy|Note 54 [Mixing Entropy]]]
- `constrained_by` -> [[Note_55_NTG.1.4|Note 55 [NTG.1.4]]]
- `evidenced_by` -> [[EV_p084_nptrng_02_001]]
- `part_of` -> [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]]
- `part_of` -> [[CCN-NPTRNG-DESIGN]]
- `requires_input` -> [[I_IMP_NP]]
- `requires_input` -> [[I_TDS_NP]]
- `validated_by` -> [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]]

## Incoming edges
- [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]] -> `has_requirement`
- [[CCN-NPTRNG]] -> `has_requirement`
- [[CCN-NPTRNG-DESIGN]] -> `has_requirement`
- [[EV_p084_nptrng_02_001]] -> `references`
- [[Table_23_Entropy_Pool_Notes|Table 23. Entropy Pool – Notes]] -> `summarizes`
- [[I_IMP_NP]] -> `supports`
- [[I_TDS_NP]] -> `supports`
- [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]] -> `validates`
