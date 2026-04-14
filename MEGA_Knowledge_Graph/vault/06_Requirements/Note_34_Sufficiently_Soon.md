---
id: note-34
title: "Note 34 [Sufficiently Soon]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 57
page_end: 58
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.1 Online Test
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 34
  - Sufficiently Soon
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 34 [Sufficiently Soon]

## Normative note
Note 34 [Sufficiently Soon]

To ensure that any non-tolerable parameter deviation is detected sufficiently soon, the Online Test shall be executed continuously during operation of the PTRNG. Note 34 [Sufficiently Soon] Moreover, the size of the Online Test window shall be selected and justified to provide a balance between statistical reliability and timely detection, so that parameter drifts do not go undetected for an unacceptable duration.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.1 Online Test.

## Relations
- Parent: [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]], [[CCN-PTRNG]], [[CCN-PTRNG-HEALTH]], [[Table_11_Online_Test_Notes|Table 11. Online Test – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p057_note_34_sufficiently_soon_001]]

## Evidence
- Pages 57 to 58: Note 34 [Sufficiently Soon] To ensure that any non-tolerable parameter deviation is detected sufficiently soon, the Online Test shall be executed continuously during operation of the PTRNG. Note 34 [Sufficiently Soon] Moreover, the size of the Online Test window shall be selected and justified to provide a balance between statistical reliability and timely detection, so that parameter drifts do not go undetected for an unacceptable duration. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p057_note_34_sufficiently_soon_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p057_note_34_sufficiently_soon_001]]
- `part_of` -> [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]]

## Incoming edges
- [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]] -> `constrained_by`
- [[PTRNG.12]] -> `constrained_by`
- [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-HEALTH]] -> `has_note`
- [[Table_11_Online_Test_Notes|Table 11. Online Test – Notes]] -> `has_note`
- [[EV_p057_note_34_sufficiently_soon_001]] -> `references`
