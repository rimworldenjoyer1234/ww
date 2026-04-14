---
id: req-drng-05
title: DRNG.05
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 107
page_end: 107
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.1 Hash-Based DRBGs
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-ALGORITHMIC/90A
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

# DRNG.05

## Normative text
- The TOE shall [DRNG.05] comply with all applicable requirements defined in [SP 800-90A], based on the DRBG scheme it implements (e.g., Hash_DRBG or HMAC_DRBG). - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.1 Hash-Based DRBGs. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.1_Hash-Based_DRBGs|5.4.1.3.1 Hash-Based DRBGs]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.3.1_Hash-Based_DRBGs|5.4.1.3.1 Hash-Based DRBGs]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Inputs: [[I_90A]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ALGORITHMIC_90A|CCN-DRNG-ALGORITHMIC/90A]]
- Standards: None recorded.
- Evidence: [[EV_p107_drng_05_001]]

## Evidence
- Pages 107 to 107: - The TOE shall [DRNG.05] comply with all applicable requirements defined in [SP 800-90A], based on the DRBG scheme it implements (e.g., Hash_DRBG or HMAC_DRBG). - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p107_drng_05_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p107_drng_05_001]]
- `part_of` -> [[5.4.1.3.1_Hash-Based_DRBGs|5.4.1.3.1 Hash-Based DRBGs]]
- `part_of` -> [[CCN-DRNG-ALGORITHMIC]]
- `requires_input` -> [[I_90A]]
- `validated_by` -> [[CCN-DRNG-ALGORITHMIC_90A|CCN-DRNG-ALGORITHMIC/90A]]

## Incoming edges
- [[5.4.1.3.1_Hash-Based_DRBGs|5.4.1.3.1 Hash-Based DRBGs]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p107_drng_05_001]] -> `references`
- [[CCN-DRNG-ALGORITHMIC_90A|CCN-DRNG-ALGORITHMIC/90A]] -> `validates`
