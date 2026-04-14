---
id: req-edrng-02
title: EDRNG.02
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 121
page_end: 121
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.2 ENTROPY ACQUISITION EVALUATION
  - 6.4.1.2.1 Entropy Source Verification
requirement_ids: []
task_ids: []
test_ids:
  - CCN-EDRNG-ENTROPY/Source
note_ids: []
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# EDRNG.02

## Normative text
- The TOE shall [EDRNG.02] obtain the seed material (for the seeding procedure and reseeding procedure) from a PTRNG that belongs either to the CCN-PTRNG class or to the CCN-HPTRNG class. - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.2 ENTROPY ACQUISITION EVALUATION, 6.4.1.2.1 Entropy Source Verification. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]], [[CCN-EDRNG-ENTROPY]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]], [[CCN-EDRNG-ENTROPY]], [[CCN-EDRNG]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]]
- Standards: None recorded.
- Evidence: [[EV_p121_edrng_02_001]]

## Evidence
- Pages 121 to 121: - The TOE shall [EDRNG.02] obtain the seed material (for the seeding procedure and reseeding procedure) from a PTRNG that belongs either to the CCN-PTRNG class or to the CCN-HPTRNG class. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p121_edrng_02_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p121_edrng_02_001]]
- `part_of` -> [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]]
- `part_of` -> [[CCN-EDRNG-ENTROPY]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]]

## Incoming edges
- [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ENTROPY]] -> `has_requirement`
- [[EV_p121_edrng_02_001]] -> `references`
- [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]] -> `validates`
