---
id: req-edrng-05
title: EDRNG.05
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 123
page_end: 123
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.1 Hash-Based DRBGs
requirement_ids: []
task_ids: []
test_ids:
  - CCN-EDRNG-ALGORITHMIC/90A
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

# EDRNG.05

## Normative text
- The TOE shall [EDRNG.05] comply with all applicable requirements defined in [SP 800-90A], based on the DRBG scheme it implements (e.g., Hash_DRBG or HMAC_DRBG). - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.1 Hash-Based DRBGs. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Inputs: [[I_90A]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ALGORITHMIC_90A|CCN-EDRNG-ALGORITHMIC/90A]]
- Standards: None recorded.
- Evidence: [[EV_p123_edrng_05_001]]

## Evidence
- Pages 123 to 123: - The TOE shall [EDRNG.05] comply with all applicable requirements defined in [SP 800-90A], based on the DRBG scheme it implements (e.g., Hash_DRBG or HMAC_DRBG). - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p123_edrng_05_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p123_edrng_05_001]]
- `part_of` -> [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]]
- `part_of` -> [[CCN-EDRNG-ALGORITHMIC]]
- `requires_input` -> [[I_90A]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_90A|CCN-EDRNG-ALGORITHMIC/90A]]

## Incoming edges
- [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p123_edrng_05_001]] -> `references`
- [[CCN-EDRNG-ALGORITHMIC_90A|CCN-EDRNG-ALGORITHMIC/90A]] -> `validates`
