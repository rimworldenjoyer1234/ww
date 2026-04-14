---
id: evidence-task-ccn-edrng-algorithmic
title: EV_p118_ccn_edrng_algorithmic_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 118
page_end: 118
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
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
  - CCN-EDRNG-ALGORITHMIC
---

# EV_p118_ccn_edrng_algorithmic_001

## Evidence text
CCN-EDRNG CCN-EDRNG-ALGORITHMIC EVALUATION TASK

The tester shall: - Review the formal model of the TOE provided in I_VQ_DRNG and (using I_IMP_DRNG) that it is aligned to the TOE implementation. In addition, verify that it is properly employed to justify the algorithmic security properties required for CCN-EDRNG. - If the TOE implements Hash_DRBG or HMAC_DRBG, review I_90A to verify that the implementation complies with the applicable requirements in [SP 800-90A]; if compliance is confirmed, the previous requirement is considered fulfilled. - In all cases, the tester shall verify that appropriate evidence supports the claimed security strength.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS. It supports [[CCN-EDRNG-ALGORITHMIC]].

## Relations
- Parent: [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-EDRNG-ALGORITHMIC]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-EDRNG-ALGORITHMIC]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-EDRNG-ALGORITHMIC]]

## Incoming edges
- [[CCN-EDRNG-ALGORITHMIC]] -> `evidenced_by`
- [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
