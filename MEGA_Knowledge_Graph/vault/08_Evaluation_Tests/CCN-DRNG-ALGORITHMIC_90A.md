---
id: test-ccn-drng-algorithmic-90a
title: CCN-DRNG-ALGORITHMIC/90A
type: evaluation_test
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
task_ids:
  - CCN-DRNG-ALGORITHMIC
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-DRNG
extraction_confidence: high
---

# CCN-DRNG-ALGORITHMIC/90A

## Procedural description
CCN-DRNG-ALGORITHMIC/90A Inputs

Using I_90A, verify that all listed requirements are satisfied. This shall be done by reviewing that the evidence provided by the vendor in I_90A adequately supports compliance with each of the referenced [SP 800-90A] requirements. I_90A Note: The successful verification of this test and of CCN-DRNG- IMPLEMENTATION/MEMeC implies the successful verification of the CCN-DRNG-ALGORITHMIC/FormalModel test and the nine CCN-DRNG-ALGORITHMIC/DRG.3.X tests.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.1 Hash-Based DRBGs. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.1_Hash-Based_DRBGs|5.4.1.3.1 Hash-Based DRBGs]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.05]]
- Inputs: [[I_90A]]
- Tasks: None recorded.
- Tests: [[5.4.1.3.1_Hash-Based_DRBGs|5.4.1.3.1 Hash-Based DRBGs]], [[CCN-DRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p107_ccn_drng_algorithmic_90a_001]]

## Evidence
- Pages 107 to 107: CCN-DRNG-ALGORITHMIC/90A Inputs Using I_90A, verify that all listed requirements are satisfied. This shall be done by reviewing that the evidence provided by the vendor in I_90A adequately supports compliance with each of the referenced [SP 800-90A] requirements. I_90A Note: The successful verification of this test and of CCN-DRNG- IMPLEMENTATION/MEMeC implies the successful verification of the CCN-DRNG-ALGORITHMIC/FormalModel test and the nine CCN-DRNG-ALGORITHMIC/DRG.3.X tests.
- Evidence notes: [[EV_p107_ccn_drng_algorithmic_90a_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p107_ccn_drng_algorithmic_90a_001]]
- `part_of` -> [[5.4.1.3.1_Hash-Based_DRBGs|5.4.1.3.1 Hash-Based DRBGs]]
- `requires_input` -> [[I_90A]]
- `validates` -> [[DRNG.05]]

## Incoming edges
- [[5.4.1.3.1_Hash-Based_DRBGs|5.4.1.3.1 Hash-Based DRBGs]] -> `has_test`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p107_ccn_drng_algorithmic_90a_001]] -> `references`
- [[DRNG.05]] -> `validated_by`
