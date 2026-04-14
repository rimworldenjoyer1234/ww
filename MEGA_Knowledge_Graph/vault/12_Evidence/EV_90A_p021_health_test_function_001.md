---
id: evidence-sp90a-function-health-test-function
title: EV_90A_p021_health_test_function_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 21
page_end: 21
section_refs:
  - 8.1 DRBG Mechanism Functions
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - Health Test Function
---

# EV_90A_p021_health_test_function_001

## Evidence text
8.1 DRBG Mechanism Functions

A DRBG mechanism requires instantiate, uninstantiate, generate, and health testing functions. A DRBG mechanism includes an optional reseed function. A DRBG shall be instantiated prior to the generation of output by the DRBG. These functions are specified in Section 9.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 8.1 DRBG Mechanism Functions. It supports [[Health_Test_Function|Health Test Function]].

## Relations
- Parent: [[8.1_DRBG_Mechanism_Functions|8.1 DRBG Mechanism Functions]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[Health_Test_Function|Health Test Function]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Health_Test_Function|Health Test Function]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Health_Test_Function|Health Test Function]]

## Incoming edges
- [[Health_Test_Function|Health Test Function]] -> `evidenced_by`
- [[8.1_DRBG_Mechanism_Functions|8.1 DRBG Mechanism Functions]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
