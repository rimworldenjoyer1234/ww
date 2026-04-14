---
id: note-27
title: "Note 27 [PTG.2.2]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 53
page_end: 53
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.4 POST-PROCESSING EVALUATION
  - 2.4.1.4.1 Internal Random Numbers Entropy
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 27
  - PTG.2.2
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 27 [PTG.2.2]

## Normative note
Note 27 [PTG.2.2]

If the random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 are binary-valued, it shall be 𝑃𝑃𝑃𝑃�𝑌𝑌𝑗𝑗 = 1� ∈ (0.493, 0.507). If the random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 assume binary vectors, this condition shall be met by the projections onto the particular bits.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.4 POST-PROCESSING EVALUATION, 2.4.1.4.1 Internal Random Numbers Entropy.

## Relations
- Parent: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]], [[CCN-PTRNG]], [[CCN-PTRNG-CONDITIONING]], [[Table_10_Internal_Random_Numbers_Entropy_Notes|Table 10. Internal Random Numbers Entropy – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p053_note_27_ptg_2_2_001]]

## Evidence
- Pages 53 to 53: Note 27 [PTG.2.2] If the random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 are binary-valued, it shall be 𝑃𝑃𝑃𝑃�𝑌𝑌𝑗𝑗 = 1� ∈ (0.493, 0.507). If the random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 assume binary vectors, this condition shall be met by the projections onto the particular bits.
- Evidence notes: [[EV_p053_note_27_ptg_2_2_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p053_note_27_ptg_2_2_001]]
- `part_of` -> [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]]

## Incoming edges
- [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]] -> `constrained_by`
- [[PTRNG.10]] -> `constrained_by`
- [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-CONDITIONING]] -> `has_note`
- [[Table_10_Internal_Random_Numbers_Entropy_Notes|Table 10. Internal Random Numbers Entropy – Notes]] -> `has_note`
- [[EV_p053_note_27_ptg_2_2_001]] -> `references`
