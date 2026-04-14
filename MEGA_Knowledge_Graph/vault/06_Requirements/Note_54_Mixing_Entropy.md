---
id: note-54
title: "Note 54 [Mixing Entropy]"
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
  - Mixing Entropy
  - Note 54
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 54 [Mixing Entropy]

## Normative note
Note 54 [Mixing Entropy]

The entropy pool of the NPTRNG may either coincide with the internal state of the DRNG post-processing component or consist of a separate component. - If the entropy pool coincides with the internal state of the DRNG, the NPTRNG behaves as a DRNG that is periodically reseeded (in a way that ensures that the required entropy threshold is maintained) with raw random numbers. In this case, the intermediate random numbers coincide with the raw random numbers, and the mixing function shall be functionally equivalent to the seed and reseed procedures. - If the entropy pool is a separate component, it shall input the intermediate random numbers into the DRNG component through reseeding. In this case, the mixing function used to incorporate the raw random numbers into the entropy pool shall be cryptographic.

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
- Evidence: [[EV_p085_note_54_mixing_entropy_001]]

## Evidence
- Pages 85 to 85: Note 54 [Mixing Entropy] The entropy pool of the NPTRNG may either coincide with the internal state of the DRNG post-processing component or consist of a separate component. - If the entropy pool coincides with the internal state of the DRNG, the NPTRNG behaves as a DRNG that is periodically reseeded (in a way that ensures that the required entropy threshold is maintained) with raw random numbers. In this case, the intermediate random numbers coincide with the raw random numbers, and the mixing function shall be functionally equivalent to the seed and reseed procedures. - If the entropy poo...
- Evidence notes: [[EV_p085_note_54_mixing_entropy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p085_note_54_mixing_entropy_001]]
- `part_of` -> [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]]

## Incoming edges
- [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]] -> `constrained_by`
- [[NPTRNG.02]] -> `constrained_by`
- [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]] -> `has_note`
- [[CCN-NPTRNG]] -> `has_note`
- [[CCN-NPTRNG-DESIGN]] -> `has_note`
- [[Table_23_Entropy_Pool_Notes|Table 23. Entropy Pool – Notes]] -> `has_note`
- [[EV_p085_note_54_mixing_entropy_001]] -> `references`
