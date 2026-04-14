---
id: note-48
title: "Note 48 [Inner PTRNG Health]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 71
page_end: 72
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.2 ENTROPY SOURCE EVALUATION
  - 3.4.1.2.1 PTRNG Evaluation
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Inner PTRNG Health
  - Note 48
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 48 [Inner PTRNG Health]

## Normative note
Note 48 [Inner PTRNG Health]

The health tests implemented by the inner CCN-PTRNG shall take into account that the CCN-DRNG post-processing component acts as the consuming application of the intermediate random numbers. In particular, the DRNG shall be treated as an entropy buffer that may hold some residual entropy even after the failure of the physical noise source. Therefore, alarms raised by the inner PTRNG Health Test must trigger output control logic at the CCN-HPTRNG level. In particular, in the case of the Total Failure Test, after a total failure: - If no intermediate random numbers are available, the TOE shall not output any further internal random numbers. Note 48 [Inner PTRNG Health] - Alternatively, if intermediate random numbers are available and - taking into account the role of the DRNG’s effective internal state - the TOE shall output at most t′ bits, where t′ is the amount of entropy remaining in the DRNG’s internal state prior to failure. This note shall be evaluated (and the vendor shall provide evidence for it) in the context of the CCN-PTRNG-HEALTH evaluation task of the inner PTRNG employed by the TOE.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.2 ENTROPY SOURCE EVALUATION, 3.4.1.2.1 PTRNG Evaluation.

## Relations
- Parent: [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]], [[CCN-HPTRNG]], [[CCN-HPTRNG-SOURCE]], [[Table_19_PTRNG_Evaluation_Notes|Table 19. PTRNG Evaluation – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p071_note_48_inner_ptrng_health_001]]

## Evidence
- Pages 71 to 72: Note 48 [Inner PTRNG Health] The health tests implemented by the inner CCN-PTRNG shall take into account that the CCN-DRNG post-processing component acts as the consuming application of the intermediate random numbers. In particular, the DRNG shall be treated as an entropy buffer that may hold some residual entropy even after the failure of the physical noise source. Therefore, alarms raised by the inner PTRNG Health Test must trigger output control logic at the CCN-HPTRNG level. In particular, in the case of the Total Failure Test, after a total failure: - If no intermediate random numbers...
- Evidence notes: [[EV_p071_note_48_inner_ptrng_health_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p071_note_48_inner_ptrng_health_001]]
- `part_of` -> [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]]

## Incoming edges
- [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]] -> `constrained_by`
- [[HPTRNG.02]] -> `constrained_by`
- [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]] -> `has_note`
- [[CCN-HPTRNG]] -> `has_note`
- [[CCN-HPTRNG-SOURCE]] -> `has_note`
- [[Table_19_PTRNG_Evaluation_Notes|Table 19. PTRNG Evaluation – Notes]] -> `has_note`
- [[EV_p071_note_48_inner_ptrng_health_001]] -> `references`
