---
id: note-62
title: "Note 62 [Failure Modes]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 91
page_end: 91
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.3 HEALTH TESTING REVIEW
  - 4.4.1.3.1 Continuous Tests
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 62
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 62 [Failure Modes]

## Normative note
Note 62 [Failure Modes]

The design of the implemented continuous tests shall be justified by a detailed study of all possible noise source failure modes. This study shall identify technically plausible failure scenarios, describe their impact on the raw random numbers and explain how each scenario is reliably detected by the tests. This study shall be based on (or be part of) the heuristic analysis of the noise sources evaluated by the CCN-NPTRNG-ENTROPY/HeuristicAnalysis evaluation test.

## Role in Source Document
This note is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.1 Continuous Tests.

## Relations
- Parent: [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]], [[CCN-NPTRNG]], [[CCN-NPTRNG-HEALTH]], [[Table_27_Continuous_Test_Notes|Table 27. Continuous Test – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p091_note_62_failure_modes_001]]

## Evidence
- Pages 91 to 91: Note 62 [Failure Modes] The design of the implemented continuous tests shall be justified by a detailed study of all possible noise source failure modes. This study shall identify technically plausible failure scenarios, describe their impact on the raw random numbers and explain how each scenario is reliably detected by the tests. This study shall be based on (or be part of) the heuristic analysis of the noise sources evaluated by the CCN-NPTRNG-ENTROPY/HeuristicAnalysis evaluation test.
- Evidence notes: [[EV_p091_note_62_failure_modes_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p091_note_62_failure_modes_001]]
- `part_of` -> [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]]

## Incoming edges
- [[CCN-NPTRNG-HEALTH_ContinuousTest|CCN-NPTRNG-HEALTH/ContinuousTest]] -> `constrained_by`
- [[NPTRNG.06]] -> `constrained_by`
- [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]] -> `has_note`
- [[CCN-NPTRNG]] -> `has_note`
- [[CCN-NPTRNG-HEALTH]] -> `has_note`
- [[Table_27_Continuous_Test_Notes|Table 27. Continuous Test – Notes]] -> `has_note`
- [[EV_p091_note_62_failure_modes_001]] -> `references`
