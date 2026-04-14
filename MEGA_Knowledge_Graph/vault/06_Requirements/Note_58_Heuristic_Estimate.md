---
id: note-58
title: "Note 58 [Heuristic Estimate]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 88
page_end: 88
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.2 ENTROPY ESTIMATION
  - 4.4.1.2.1 Heuristic Analysis
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Heuristic Estimate
  - Note 58
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 58 [Heuristic Estimate]

## Normative note
Note 58 [Heuristic Estimate]

The heuristic analysis of the noise sources shall provide a conservative ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 estimate of the min-entropy per raw random number bit, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . It shall be supported by technical arguments and empirical evidence demonstrating that the estimated value does not overestimate the true entropy of the noise source. Additionally, the heuristic analysis and its associated entropy estimate shall serve as a basis for the design of the noise source, guiding the selection and tunning of entropy-relevant parameters.

## Role in Source Document
This note is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.2 ENTROPY ESTIMATION, 4.4.1.2.1 Heuristic Analysis.

## Relations
- Parent: [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]], [[CCN-NPTRNG]], [[CCN-NPTRNG-ENTROPY]], [[Table_25_Heuristic_Analysis_Notes|Table 25. Heuristic Analysis – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p088_note_58_heuristic_estimate_001]]

## Evidence
- Pages 88 to 88: Note 58 [Heuristic Estimate] The heuristic analysis of the noise sources shall provide a conservative ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 estimate of the min-entropy per raw random number bit, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . It shall be supported by technical arguments and empirical evidence demonstrating that the estimated value does not overestimate the true entropy of the noise source. Additionally, the heuristic analysis and its associated entropy estimate shall serve as a basis for the design of the noise source, guiding the selection and tunning of entropy-relevant parameters.
- Evidence notes: [[EV_p088_note_58_heuristic_estimate_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p088_note_58_heuristic_estimate_001]]
- `part_of` -> [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]]

## Incoming edges
- [[CCN-NPTRNG-ENTROPY_HeuristicAnalysis|CCN-NPTRNG-ENTROPY/HeuristicAnalysis]] -> `constrained_by`
- [[NPTRNG.04]] -> `constrained_by`
- [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]] -> `has_note`
- [[CCN-NPTRNG]] -> `has_note`
- [[CCN-NPTRNG-ENTROPY]] -> `has_note`
- [[Table_25_Heuristic_Analysis_Notes|Table 25. Heuristic Analysis – Notes]] -> `has_note`
- [[EV_p088_note_58_heuristic_estimate_001]] -> `references`
