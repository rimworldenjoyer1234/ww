---
id: test-ccn-edrng-algorithmic-90a
title: CCN-EDRNG-ALGORITHMIC/90A
type: evaluation_test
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
task_ids:
  - CCN-EDRNG-ALGORITHMIC
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# CCN-EDRNG-ALGORITHMIC/90A

## Procedural description
CCN-EDRNG-ALGORITHMIC/90A Inputs

Using I_90A, verify that all listed requirements are satisfied. This shall be done by reviewing that the evidence provided by the I_90A vendor in I_90A adequately supports compliance with each of the referenced [SP 800-90A] requirements.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.1 Hash-Based DRBGs. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.05]]
- Inputs: [[I_90A]]
- Tasks: None recorded.
- Tests: [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]], [[CCN-EDRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p123_ccn_edrng_algorithmic_90a_001]]

## Evidence
- Pages 123 to 123: CCN-EDRNG-ALGORITHMIC/90A Inputs Using I_90A, verify that all listed requirements are satisfied. This shall be done by reviewing that the evidence provided by the I_90A vendor in I_90A adequately supports compliance with each of the referenced [SP 800-90A] requirements.
- Evidence notes: [[EV_p123_ccn_edrng_algorithmic_90a_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p123_ccn_edrng_algorithmic_90a_001]]
- `part_of` -> [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]]
- `requires_input` -> [[I_90A]]
- `validates` -> [[EDRNG.05]]

## Incoming edges
- [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]] -> `has_test`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p123_ccn_edrng_algorithmic_90a_001]] -> `references`
- [[EDRNG.05]] -> `validated_by`
