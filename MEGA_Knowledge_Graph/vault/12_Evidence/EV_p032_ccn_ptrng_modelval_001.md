---
id: evidence-task-ccn-ptrng-modelval
title: EV_p032_ccn_ptrng_modelval_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 32
page_end: 32
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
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
  - CCN-PTRNG-MODELVAL
---

# EV_p032_ccn_ptrng_modelval_001

## Evidence text
CCN-PTRNG CCN-PTRNG-MODELVAL EVALUATION TASK

The tester shall validate, using I_VAL, that the stochastic model (I_SM) accurately reflects the behavior of the TOE’s noise source and supports a conservative and empirically justified min-entropy per raw random number bit bound across the entire admissible range of environmental conditions.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS. It supports [[CCN-PTRNG-MODELVAL]].

## Relations
- Parent: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-PTRNG-MODELVAL]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-PTRNG-MODELVAL]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-PTRNG-MODELVAL]]

## Incoming edges
- [[CCN-PTRNG-MODELVAL]] -> `evidenced_by`
- [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
