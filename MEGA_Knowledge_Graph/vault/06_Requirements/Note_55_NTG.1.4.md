---
id: note-55
title: "Note 55 [NTG.1.4]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 85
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
aliases:
  - NTG.1.4
  - Note 55
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 55 [NTG.1.4]

## Normative note
Note 55 [NTG.1.4]

At startup, the NPTRNG shall not generate any internal random numbers until the following condition has been met: the entropy pool has collected at least 240 bits of min-entropy from at least two different noise sources each. Both noise sources shall rely on different principles to provide randomness. Viewed as a DRNG, the NPTRNG shall be seeded using 240 bits of min-entropy from each of the two noise sources. If the entropy pool is separate from the DRNG’s internal state, the DRNG shall be (re)seeded after this condition has been fulfilled before any internal random number is output. Note1: NPTRNGs often derive randomness from the timing of events. Different types of events (such as user interactions, incoming network packets, or system-level events) can be considered distinct non-physical noise sources, even if they share the same sampling mechanism (e.g., interrupt timestamps). Note2: Any entropy estimation for the raw random numbers shall be derived from structured heuristic analysis of the noise sources, that have been successfully verified by the CCN-NPTRNG-ENTROPY/HeuristicAnalysis evaluation test.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.2 Entropy Pool.

## Relations
- Parent: [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]], [[CCN-NPTRNG]], [[CCN-NPTRNG-DESIGN]], [[Table_23_Entropy_Pool_Notes|Table 23. Entropy Pool – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p085_note_55_ntg_1_4_001]]

## Evidence
- Pages 85 to 85: Note 55 [NTG.1.4] At startup, the NPTRNG shall not generate any internal random numbers until the following condition has been met: the entropy pool has collected at least 240 bits of min-entropy from at least two different noise sources each. Both noise sources shall rely on different principles to provide randomness. Viewed as a DRNG, the NPTRNG shall be seeded using 240 bits of min-entropy from each of the two noise sources. If the entropy pool is separate from the DRNG’s internal state, the DRNG shall be (re)seeded after this condition has been fulfilled before any internal random numbe...
- Evidence notes: [[EV_p085_note_55_ntg_1_4_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p085_note_55_ntg_1_4_001]]
- `part_of` -> [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]]

## Incoming edges
- [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]] -> `constrained_by`
- [[NPTRNG.02]] -> `constrained_by`
- [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]] -> `has_note`
- [[CCN-NPTRNG]] -> `has_note`
- [[CCN-NPTRNG-DESIGN]] -> `has_note`
- [[Table_23_Entropy_Pool_Notes|Table 23. Entropy Pool – Notes]] -> `has_note`
- [[EV_p085_note_55_ntg_1_4_001]] -> `references`
