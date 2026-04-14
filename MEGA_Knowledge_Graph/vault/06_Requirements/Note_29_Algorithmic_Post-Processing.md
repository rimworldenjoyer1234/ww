---
id: note-29
title: "Note 29 [Algorithmic Post-Processing]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 54
page_end: 54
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
  - Algorithmic Post-Processing
  - Note 29
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 29 [Algorithmic Post-Processing]

## Normative note
Note 29 [Algorithmic Post-Processing]

If the TOE implements an algorithmic post-processing function, it shall be tailored to the Digital Stochastic Model. This implies that a mathematical justification - consistent with the Digital Stochastic Mode – shall be provided to demonstrate compliance to the requirements defined in [PTRNG.10] and Note 27. Furthermore, statistical evidence shall be provided to support the above- mentioned. Note1: A stochastic model for the internal random numbers can be provided to support this requirement. Note2: Section 5.1 from [FCRNG] provides examples of algorithmic post- processing functions, as well as related justifications.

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
- Evidence: [[EV_p054_note_29_algorithmic_post_processing_001]]

## Evidence
- Pages 54 to 54: Note 29 [Algorithmic Post-Processing] If the TOE implements an algorithmic post-processing function, it shall be tailored to the Digital Stochastic Model. This implies that a mathematical justification - consistent with the Digital Stochastic Mode – shall be provided to demonstrate compliance to the requirements defined in [PTRNG.10] and Note 27. Furthermore, statistical evidence shall be provided to support the above- mentioned. Note1: A stochastic model for the internal random numbers can be provided to support this requirement. Note2: Section 5.1 from [FCRNG] provides examples of algorit...
- Evidence notes: [[EV_p054_note_29_algorithmic_post_processing_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p054_note_29_algorithmic_post_processing_001]]
- `part_of` -> [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]]

## Incoming edges
- [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]] -> `constrained_by`
- [[PTRNG.10]] -> `constrained_by`
- [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-CONDITIONING]] -> `has_note`
- [[Table_10_Internal_Random_Numbers_Entropy_Notes|Table 10. Internal Random Numbers Entropy – Notes]] -> `has_note`
- [[EV_p054_note_29_algorithmic_post_processing_001]] -> `references`
