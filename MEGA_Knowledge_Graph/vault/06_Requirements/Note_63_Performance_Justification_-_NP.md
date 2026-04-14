---
id: note-63
title: "Note 63 [Performance Justification - NP]"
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
  - Note 63
  - Performance Justification - NP
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 63 [Performance Justification - NP]

## Normative note
Note 63 [Performance Justification - NP]

Continuous tests shall be effective in the sense that they reliably detect any non-tolerable degradation of entropy or a catastrophic failure and do so early enough to prevent the generation of excessive weak internal random numbers. For each implemented continuous test: - Reasonable false alarm and silent failures probabilities shall be selected, denoted by 𝛼𝛼 and 𝛽𝛽, respectively, based on the details of the TOE and its consuming application. In any case, the false alarm probability shall be between 2−20 and 2−40 - Cutoff values shall be derived from 𝛼𝛼 and the min-entropy per raw ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 random number bit estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 .

- The tester shall perform the following evaluation test:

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
- Evidence: [[EV_p091_note_63_performance_justification_np_001]]

## Evidence
- Pages 91 to 91: Note 63 [Performance Justification - NP] Continuous tests shall be effective in the sense that they reliably detect any non-tolerable degradation of entropy or a catastrophic failure and do so early enough to prevent the generation of excessive weak internal random numbers. For each implemented continuous test: - Reasonable false alarm and silent failures probabilities shall be selected, denoted by 𝛼𝛼 and 𝛽𝛽, respectively, based on the details of the TOE and its consuming application. In any case, the false alarm probability shall be between 2−20 and 2−40 - Cutoff values shall be derived fr...
- Evidence notes: [[EV_p091_note_63_performance_justification_np_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p091_note_63_performance_justification_np_001]]
- `part_of` -> [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]]

## Incoming edges
- [[CCN-NPTRNG-HEALTH_ContinuousTest|CCN-NPTRNG-HEALTH/ContinuousTest]] -> `constrained_by`
- [[NPTRNG.06]] -> `constrained_by`
- [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]] -> `has_note`
- [[CCN-NPTRNG]] -> `has_note`
- [[CCN-NPTRNG-HEALTH]] -> `has_note`
- [[Table_27_Continuous_Test_Notes|Table 27. Continuous Test – Notes]] -> `has_note`
- [[EV_p091_note_63_performance_justification_np_001]] -> `references`
