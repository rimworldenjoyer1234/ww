---
id: evidence-req-nptrng-02
title: EV_p084_nptrng_02_001
type: evidence_chunk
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
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - NPTRNG.02
---

# EV_p084_nptrng_02_001

## Evidence text
- The TOE shall [NPTRNG.02]: - Implement an entropy pool and an entropy counter that tracks the estimated amount of entropy currently stored in the entropy pool. - Comply with the specific notes listed in the table below:

Entropy Pool CCN Class Notes Note 53 CCN-NPTRNG Note 54 Note 55

Table 23. Entropy Pool – Notes

Note 53 [Entropy Counter]

The entropy counter, which can be implicit or explicit, shall comply with the following conditions: - It shall be initialized to zero. - It shall be incremented by the estimated amount of entropy contributed by each block of raw random numbers mixed into the entropy pool. - It shall be decremented by the number of bits extracted from the pool as internal random numbers. - Its updates shall be consistent with the behavior of the mixing function. - Its value shall never exceed the maximum amount of entropy that the pool can store, determined by the data size of the entropy pool. - Most importantly, the TOE shall never output more internal random number bits than indicated by the current value of the entropy counter. Note: Any entropy estimation for the raw random numbers shall be derived from structured heuristic analysis of the noise sources, that have been successfully verified by the CCN-NPTRNG-ENTROPY/HeuristicAnalysis evaluation test. Note 54 [Mixing Entropy]

The entropy pool of the NPTRNG may either coincide with the internal state of the DRNG post-processing component or consist of a separate component. - If the entropy pool coincides with the internal state of the DRNG, the NPTRNG behaves as a DRNG that is periodically reseeded (in a way that ensures that the required entropy threshold is maintained) with raw random numbers. In this case, the intermediate random numbers coincide with the raw random numbers, and the mixing function shall be functionally equivalent to the seed and reseed procedures. - If the entropy pool is a separate component, it shall input the intermediate random numbers into the DRNG component throu

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.2 Entropy Pool. It supports [[NPTRNG.02]].

## Relations
- Parent: [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[NPTRNG.02]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[NPTRNG.02]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[NPTRNG.02]]

## Incoming edges
- [[NPTRNG.02]] -> `evidenced_by`
- [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
