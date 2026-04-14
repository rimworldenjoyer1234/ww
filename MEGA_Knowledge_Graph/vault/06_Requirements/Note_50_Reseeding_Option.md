---
id: note-50
title: "Note 50 [Reseeding Option]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 74
page_end: 74
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.3 POST-PROCESSING EVALUATION
  - 3.4.1.3.2 Entropy Injection
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 50
  - Reseeding Option
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 50 [Reseeding Option]

## Normative note
Note 50 [Reseeding Option]

If the reseeding procedure is used to incorporate the intermediate random numbers, the state transition function of the DRNG shall be applied after the last internal random number has been generated. When the PTRNG starts, the internal state of the DRNG (used as the cryptographic post-processing component) has not yet received any entropy from the intermediate random numbers. Thus, only during start-up may a seeding procedure be used instead of a reseeding procedure.

## Role in Source Document
This note is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.3 POST-PROCESSING EVALUATION, 3.4.1.3.2 Entropy Injection.

## Relations
- Parent: [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]], [[CCN-HPTRNG]], [[CCN-HPTRNG-POSTPROCESSING]], [[Table_20_Entropy_Injection_Notes|Table 20. Entropy Injection – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p074_note_50_reseeding_option_001]]

## Evidence
- Pages 74 to 74: Note 50 [Reseeding Option] If the reseeding procedure is used to incorporate the intermediate random numbers, the state transition function of the DRNG shall be applied after the last internal random number has been generated. When the PTRNG starts, the internal state of the DRNG (used as the cryptographic post-processing component) has not yet received any entropy from the intermediate random numbers. Thus, only during start-up may a seeding procedure be used instead of a reseeding procedure.
- Evidence notes: [[EV_p074_note_50_reseeding_option_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p074_note_50_reseeding_option_001]]
- `part_of` -> [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]]

## Incoming edges
- [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]] -> `constrained_by`
- [[HPTRNG.04]] -> `constrained_by`
- [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]] -> `has_note`
- [[CCN-HPTRNG]] -> `has_note`
- [[CCN-HPTRNG-POSTPROCESSING]] -> `has_note`
- [[Table_20_Entropy_Injection_Notes|Table 20. Entropy Injection – Notes]] -> `has_note`
- [[EV_p074_note_50_reseeding_option_001]] -> `references`
