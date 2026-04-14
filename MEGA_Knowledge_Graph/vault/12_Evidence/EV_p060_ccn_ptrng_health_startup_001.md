---
id: evidence-test-ccn-ptrng-health-startup
title: EV_p060_ccn_ptrng_health_startup_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 60
page_end: 60
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.3 Start-Up Test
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
  - CCN-PTRNG-HEALTH/StartUp
---

# EV_p060_ccn_ptrng_health_startup_001

## Evidence text
CCN-PTRNG-HEALTH/StartUp Inputs

Verify, using I_HEALTH, that the PTRNG does not output any internal random number until the Start-Up Test has passed with success. Verify that the evidence presented in I_HEALTH demonstrates the I_HEALTH compliance of the Start-Up Test with the specific notes listed in Table 13. If deemed necessary, perform additional independent checks or simulations to confirm the claimed detection performance.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.3 Start-Up Test. It supports [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]].

## Relations
- Parent: [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]]

## Incoming edges
- [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]] -> `evidenced_by`
- [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
