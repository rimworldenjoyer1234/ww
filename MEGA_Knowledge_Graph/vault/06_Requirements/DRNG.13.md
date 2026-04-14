---
id: req-drng-13
title: DRNG.13
type: requirement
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
task_ids: []
test_ids:
  - CCN-DRNG-ALGORITHMIC/DRG.3.9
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

# DRNG.13

## Normative text
- The TOE shall [DRNG.13] implement a cryptographic and one-way state transition function, 𝜙𝜙, and a cryptographic output function, 𝜓𝜓. - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.9 DRNG Functions. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.9_DRNG_Functions|5.4.1.3.9 DRNG Functions]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.3.9_DRNG_Functions|5.4.1.3.9 DRNG Functions]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]], [[I_IMP_DRNG]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]]
- Standards: None recorded.
- Evidence: [[EV_p114_drng_13_001]]

## Evidence
- Pages 114 to 114: - The TOE shall [DRNG.13] implement a cryptographic and one-way state transition function, 𝜙𝜙, and a cryptographic output function, 𝜓𝜓. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p114_drng_13_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p114_drng_13_001]]
- `part_of` -> [[5.4.1.3.9_DRNG_Functions|5.4.1.3.9 DRNG Functions]]
- `part_of` -> [[CCN-DRNG-ALGORITHMIC]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]]

## Incoming edges
- [[5.4.1.3.9_DRNG_Functions|5.4.1.3.9 DRNG Functions]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p114_drng_13_001]] -> `references`
- [[I_IMP_DRNG]] -> `supports`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]] -> `validates`
