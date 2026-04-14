---
id: evidence-task-ccn-drng-algorithmic
title: EV_p100_ccn_drng_algorithmic_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 100
page_end: 100
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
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
  - CCN-DRNG-ALGORITHMIC
---

# EV_p100_ccn_drng_algorithmic_001

## Evidence text
CCN-DRNG CCN-DRNG-ALGORITHMIC EVALUATION TASK

The tester shall: - If the TOE implements Hash_DRBG or HMAC_DRBG, review I_90A to verify that the implementation complies with the applicable requirements in [SP 800-90A]; if compliance is confirmed, the previous requirement is considered fulfilled. - Otherwise, review the formal model of the TOE provided in I_VQ_DRNG and (using I_IMP_DRNG) that it is aligned to the TOE implementation. In addition, verify that it is properly employed to justify the algorithmic security properties required for CCN-DRNG. In all cases, the tester shall verify that appropriate evidence supports the claimed security strength.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS. It supports [[CCN-DRNG-ALGORITHMIC]].

## Relations
- Parent: [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-DRNG-ALGORITHMIC]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-DRNG-ALGORITHMIC]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-DRNG-ALGORITHMIC]]

## Incoming edges
- [[CCN-DRNG-ALGORITHMIC]] -> `evidenced_by`
- [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
