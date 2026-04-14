---
id: test-ccn-drng-algorithmic-drg-3-9
title: CCN-DRNG-ALGORITHMIC/DRG.3.9
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 114
page_end: 114
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.9 DRNG Functions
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

# CCN-DRNG-ALGORITHMIC/DRG.3.9

## Procedural description
CCN-DRNG-ALGORITHMIC/DRG.3.9 Inputs

Review I_VQ_DRNG and perform an implementation code review (using I_IMP_DRNG) to verify that: I_VQ_DRNG - The transition function, 𝜙𝜙, is one-way and I_IMP_DRNG cryptographic function, and - the output function, 𝜓𝜓, is cryptographic.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.9 DRNG Functions. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.9_DRNG_Functions|5.4.1.3.9 DRNG Functions]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.13]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.3.9_DRNG_Functions|5.4.1.3.9 DRNG Functions]], [[CCN-DRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p114_ccn_drng_algorithmic_drg_3_9_001]]

## Evidence
- Pages 114 to 114: CCN-DRNG-ALGORITHMIC/DRG.3.9 Inputs Review I_VQ_DRNG and perform an implementation code review (using I_IMP_DRNG) to verify that: I_VQ_DRNG - The transition function, 𝜙𝜙, is one-way and I_IMP_DRNG cryptographic function, and - the output function, 𝜓𝜓, is cryptographic.
- Evidence notes: [[EV_p114_ccn_drng_algorithmic_drg_3_9_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p114_ccn_drng_algorithmic_drg_3_9_001]]
- `part_of` -> [[5.4.1.3.9_DRNG_Functions|5.4.1.3.9 DRNG Functions]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.13]]

## Incoming edges
- [[5.4.1.3.9_DRNG_Functions|5.4.1.3.9 DRNG Functions]] -> `has_test`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p114_ccn_drng_algorithmic_drg_3_9_001]] -> `references`
- [[DRNG.13]] -> `validated_by`
