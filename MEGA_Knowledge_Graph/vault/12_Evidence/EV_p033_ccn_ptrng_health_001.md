---
id: evidence-task-ccn-ptrng-health
title: EV_p033_ccn_ptrng_health_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 33
page_end: 33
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
  - CCN-PTRNG-HEALTH
---

# EV_p033_ccn_ptrng_health_001

## Evidence text
CCN-PTRNG CCN-PTRNG-HEALTH EVALUATION TASK

The tester shall examine I_HEALTH and verify that the TOE applies: - An Online Test tailored to the stochastic model capable of effectively detecting entropy degradations. - A Start-Up Test that prevents the generation of internal random numbers until successfully passed. - A Total Failure Test designed to detect catastrophic failures of the noise source based on a study of its failure modes.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS. It supports [[CCN-PTRNG-HEALTH]].

## Relations
- Parent: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-PTRNG-HEALTH]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-PTRNG-HEALTH]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-PTRNG-HEALTH]]

## Incoming edges
- [[CCN-PTRNG-HEALTH]] -> `evidenced_by`
- [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
