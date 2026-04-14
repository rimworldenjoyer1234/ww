---
id: evidence-task-ccn-drng-entropy
title: EV_p100_ccn_drng_entropy_001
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
  - CCN-DRNG-ENTROPY
---

# EV_p100_ccn_drng_entropy_001

## Evidence text
CCN-DRNG CCN-DRNG-ENTROPY EVALUATION TASK

The tester shall review I_VQ_DRNG (or I_90A), to verify that the TOE obtains its seed material from a valid entropy source. The tester shall also verify that the seeding and, if implemented, the reseeding procedures are sufficient to ensure that the resulting internal state contains at least 240 bits of min-entropy.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS. It supports [[CCN-DRNG-ENTROPY]].

## Relations
- Parent: [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-DRNG-ENTROPY]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-DRNG-ENTROPY]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-DRNG-ENTROPY]]

## Incoming edges
- [[CCN-DRNG-ENTROPY]] -> `evidenced_by`
- [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
