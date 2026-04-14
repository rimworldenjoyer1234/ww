---
id: note-57
title: "Note 57 [Unpredictability Justification]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 87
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
  - Note 57
  - Unpredictability Justification
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 57 [Unpredictability Justification]

## Normative note
Note 57 [Unpredictability Justification]

Heuristic analysis of the noise sources shall be substantiated with system-level or architectural reasoning that explains why the output is unpredictable. This justification shall: - Define the operational conditions and configuration parameters under which the noise source is expected to function as intended. - Clearly identify the origin of randomness exploited by the non-physical noise source. Note 57 [Unpredictability Justification] - Demonstrate that, if the operational conditions are met, an external attacker shall not be able to significantly degrade the entropy of the NPTRNG. - Consider realistic attack vectors, including the attacker’s ability to observe or influence the noise source.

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
- Evidence: [[EV_p087_note_57_unpredictability_justification_001]]

## Evidence
- Pages 87 to 88: Note 57 [Unpredictability Justification] Heuristic analysis of the noise sources shall be substantiated with system-level or architectural reasoning that explains why the output is unpredictable. This justification shall: - Define the operational conditions and configuration parameters under which the noise source is expected to function as intended. - Clearly identify the origin of randomness exploited by the non-physical noise source. Note 57 [Unpredictability Justification] - Demonstrate that, if the operational conditions are met, an external attacker shall not be able to significantly...
- Evidence notes: [[EV_p087_note_57_unpredictability_justification_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p087_note_57_unpredictability_justification_001]]
- `part_of` -> [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]]

## Incoming edges
- [[CCN-NPTRNG-ENTROPY_HeuristicAnalysis|CCN-NPTRNG-ENTROPY/HeuristicAnalysis]] -> `constrained_by`
- [[NPTRNG.04]] -> `constrained_by`
- [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]] -> `has_note`
- [[CCN-NPTRNG]] -> `has_note`
- [[CCN-NPTRNG-ENTROPY]] -> `has_note`
- [[Table_25_Heuristic_Analysis_Notes|Table 25. Heuristic Analysis – Notes]] -> `has_note`
- [[EV_p087_note_57_unpredictability_justification_001]] -> `references`
