---
id: req-drng-02
title: DRNG.02
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 103
page_end: 103
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.2 ENTROPY ACQUISITION EVALUATION
  - 5.4.1.2.1 Entropy Source Verification
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-ENTROPY/Source
note_ids: []
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-DRNG
extraction_confidence: high
---

# DRNG.02

## Normative text
- The TOE shall [DRNG.02] obtain the seed material (for the seeding procedure and reseeding procedure) from: - a PTRNG of class CCN-PTRNG, - a PTRNG of class CCN-HPTRNG, - an NPTRNG of class CCN-NPTRNG, - a DRNG of class CCN-EDRNG. - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.2 ENTROPY ACQUISITION EVALUATION, 5.4.1.2.1 Entropy Source Verification. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]], [[CCN-DRNG-ENTROPY]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]], [[CCN-DRNG-ENTROPY]], [[CCN-DRNG]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]]
- Standards: None recorded.
- Evidence: [[EV_p103_drng_02_001]]

## Evidence
- Pages 103 to 103: - The TOE shall [DRNG.02] obtain the seed material (for the seeding procedure and reseeding procedure) from: - a PTRNG of class CCN-PTRNG, - a PTRNG of class CCN-HPTRNG, - an NPTRNG of class CCN-NPTRNG, - a DRNG of class CCN-EDRNG. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p103_drng_02_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p103_drng_02_001]]
- `part_of` -> [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]]
- `part_of` -> [[CCN-DRNG-ENTROPY]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]]

## Incoming edges
- [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ENTROPY]] -> `has_requirement`
- [[EV_p103_drng_02_001]] -> `references`
- [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]] -> `validates`
