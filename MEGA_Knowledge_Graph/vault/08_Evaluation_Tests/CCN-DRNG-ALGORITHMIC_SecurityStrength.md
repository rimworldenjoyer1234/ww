---
id: test-ccn-drng-algorithmic-securitystrength
title: CCN-DRNG-ALGORITHMIC/SecurityStrength
type: evaluation_test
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

# CCN-DRNG-ALGORITHMIC/SecurityStrength

## Procedural description
CCN-DRNG-ALGORITHMIC/SecurityStrength Inputs

Review I_VQ_DRNG (or I_90A) to verify that it declares a target security strength for the TOE and provides appropriate I_VQ_DRNG justification that it is effectively achieved, based on either the I_90A formal model of the DRNG or the correct selection of cryptographic parameters in line with [SP 800-90A].

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.11 Security Strength. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.11_Security_Strength|5.4.1.3.11 Security Strength]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.15]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.3.11_Security_Strength|5.4.1.3.11 Security Strength]], [[CCN-DRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p115_ccn_drng_algorithmic_securitystrength_001]]

## Evidence
- Pages 115 to 115: CCN-DRNG-ALGORITHMIC/SecurityStrength Inputs Review I_VQ_DRNG (or I_90A) to verify that it declares a target security strength for the TOE and provides appropriate I_VQ_DRNG justification that it is effectively achieved, based on either the I_90A formal model of the DRNG or the correct selection of cryptographic parameters in line with [SP 800-90A].
- Evidence notes: [[EV_p115_ccn_drng_algorithmic_securitystrength_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p115_ccn_drng_algorithmic_securitystrength_001]]
- `part_of` -> [[5.4.1.3.11_Security_Strength|5.4.1.3.11 Security Strength]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.15]]

## Incoming edges
- [[5.4.1.3.11_Security_Strength|5.4.1.3.11 Security Strength]] -> `has_test`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p115_ccn_drng_algorithmic_securitystrength_001]] -> `references`
- [[DRNG.15]] -> `validated_by`
