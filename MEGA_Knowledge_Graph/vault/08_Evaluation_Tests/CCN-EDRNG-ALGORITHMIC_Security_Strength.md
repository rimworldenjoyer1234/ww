---
id: test-ccn-edrng-algorithmic-security-strength
title: CCN-EDRNG-ALGORITHMIC/Security Strength
type: evaluation_test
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
task_ids:
  - CCN-EDRNG-ALGORITHMIC
test_ids: []
note_ids: []
aliases:
  - CCN-EDRNG-ALGORITHMIC/SecurityStrength
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# CCN-EDRNG-ALGORITHMIC/Security Strength

## Procedural description
CCN-EDRNG-ALGORITHMIC/Security Strength Inputs

Review I_VQ_DRNG (or I_90A) to verify that it declares a target security strength for the TOE and provides appropriate I_VQ_DRNG justification that it is effectively achieved, based on either the I_90A formal model of the DRNG or the correct selection of cryptographic parameters in line with [SP 800-90A].

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.12 Security Strength. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.12_Security_Strength|6.4.1.3.12 Security Strength]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.13]], [[EDRNG.16]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.3.12_Security_Strength|6.4.1.3.12 Security Strength]], [[CCN-EDRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p130_ccn_edrng_algorithmic_security_strength_001]]

## Evidence
- Pages 130 to 130: CCN-EDRNG-ALGORITHMIC/Security Strength Inputs Review I_VQ_DRNG (or I_90A) to verify that it declares a target security strength for the TOE and provides appropriate I_VQ_DRNG justification that it is effectively achieved, based on either the I_90A formal model of the DRNG or the correct selection of cryptographic parameters in line with [SP 800-90A].
- Evidence notes: [[EV_p130_ccn_edrng_algorithmic_security_strength_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p130_ccn_edrng_algorithmic_security_strength_001]]
- `part_of` -> [[6.4.1.3.12_Security_Strength|6.4.1.3.12 Security Strength]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.13]]
- `validates` -> [[EDRNG.16]]

## Incoming edges
- [[6.4.1.3.12_Security_Strength|6.4.1.3.12 Security Strength]] -> `has_test`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p130_ccn_edrng_algorithmic_security_strength_001]] -> `references`
- [[EDRNG.13]] -> `validated_by`
- [[EDRNG.16]] -> `validated_by`
