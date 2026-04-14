---
id: req-edrng-16
title: EDRNG.16
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 130
page_end: 130
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.12 Security Strength
requirement_ids: []
task_ids: []
test_ids:
  - CCN-EDRNG-ALGORITHMIC/Security Strength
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

# EDRNG.16

## Normative text
- The TOE shall [EDRNG.16] achieve the declared security strength, supported by justification based on its algorithmic security properties. - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.12 Security Strength. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.12_Security_Strength|6.4.1.3.12 Security Strength]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.3.12_Security_Strength|6.4.1.3.12 Security Strength]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ALGORITHMIC_Security_Strength|CCN-EDRNG-ALGORITHMIC/Security Strength]]
- Standards: None recorded.
- Evidence: [[EV_p130_edrng_16_001]]

## Evidence
- Pages 130 to 130: - The TOE shall [EDRNG.16] achieve the declared security strength, supported by justification based on its algorithmic security properties. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p130_edrng_16_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p130_edrng_16_001]]
- `part_of` -> [[6.4.1.3.12_Security_Strength|6.4.1.3.12 Security Strength]]
- `part_of` -> [[CCN-EDRNG-ALGORITHMIC]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_Security_Strength|CCN-EDRNG-ALGORITHMIC/Security Strength]]

## Incoming edges
- [[6.4.1.3.12_Security_Strength|6.4.1.3.12 Security Strength]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p130_edrng_16_001]] -> `references`
- [[CCN-EDRNG-ALGORITHMIC_Security_Strength|CCN-EDRNG-ALGORITHMIC/Security Strength]] -> `validates`
