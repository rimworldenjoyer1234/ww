---
id: evidence-test-ccn-drng-algorithmic-securitystrength
title: EV_p115_ccn_drng_algorithmic_securitystrength_001
type: evidence_chunk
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
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - CCN-DRNG-ALGORITHMIC/SecurityStrength
---

# EV_p115_ccn_drng_algorithmic_securitystrength_001

## Evidence text
CCN-DRNG-ALGORITHMIC/SecurityStrength Inputs

Review I_VQ_DRNG (or I_90A) to verify that it declares a target security strength for the TOE and provides appropriate I_VQ_DRNG justification that it is effectively achieved, based on either the I_90A formal model of the DRNG or the correct selection of cryptographic parameters in line with [SP 800-90A].

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.11 Security Strength. It supports [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]].

## Relations
- Parent: [[5.4.1.3.11_Security_Strength|5.4.1.3.11 Security Strength]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]]

## Incoming edges
- [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]] -> `evidenced_by`
- [[5.4.1.3.11_Security_Strength|5.4.1.3.11 Security Strength]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
