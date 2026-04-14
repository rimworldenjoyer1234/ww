---
id: sp90a-function-health-test-function
title: Health Test Function
type: function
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
  - function
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Health Test Function

## Definition
8.1 DRBG Mechanism Functions

A DRBG mechanism requires instantiate, uninstantiate, generate, and health testing functions. A DRBG mechanism includes an optional reseed function. A DRBG shall be instantiated prior to the generation of output by the DRBG. These functions are specified in Section 9.

## Role in Source Document
This function is grounded in SP 800-90A Rev. 1 and traced to 8.1 DRBG Mechanism Functions.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p021_health_test_function_001]]

## Evidence
- Pages 21 to 21: 8.1 DRBG Mechanism Functions A DRBG mechanism requires instantiate, uninstantiate, generate, and health testing functions. A DRBG mechanism includes an optional reseed function. A DRBG shall be instantiated prior to the generation of output by the DRBG. These functions are specified in Section 9.
- Evidence notes: [[EV_90A_p021_health_test_function_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_90A_p021_health_test_function_001]]

## Incoming edges
- [[DRBG_Mechanism|DRBG Mechanism]] -> `has_function`
- [[EV_90A_p021_health_test_function_001]] -> `references`
- [[Figure_3_DRBG_Mechanism_Functions_within_a_Single_Device|Figure 3. DRBG Mechanism Functions within a Single Device]] -> `summarizes`
