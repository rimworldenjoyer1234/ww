---
id: req-drng-15
title: DRNG.15
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 115
page_end: 115
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.11 Security Strength
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-ALGORITHMIC/SecurityStrength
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

# DRNG.15

## Normative text
- The TOE shall [DRNG.15] achieve the declared security strength, supported by justification based on its algorithmic security properties. - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.11 Security Strength. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.11_Security_Strength|5.4.1.3.11 Security Strength]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.3.11_Security_Strength|5.4.1.3.11 Security Strength]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]]
- Standards: None recorded.
- Evidence: [[EV_p115_drng_15_001]]

## Evidence
- Pages 115 to 115: - The TOE shall [DRNG.15] achieve the declared security strength, supported by justification based on its algorithmic security properties. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p115_drng_15_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p115_drng_15_001]]
- `part_of` -> [[5.4.1.3.11_Security_Strength|5.4.1.3.11 Security Strength]]
- `part_of` -> [[CCN-DRNG-ALGORITHMIC]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]]

## Incoming edges
- [[5.4.1.3.11_Security_Strength|5.4.1.3.11 Security Strength]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p115_drng_15_001]] -> `references`
- [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]] -> `validates`
