---
id: evidence-sp90a-section-11-3-2-testing-the-instantiate-function
title: EV_90A_p073_11_3_2_testing_the_instantiate_function_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 73
page_end: 73
section_refs:
  - 11.3.2 Testing the Instantiate Function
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
  - 11.3.2 Testing the Instantiate Function
---

# EV_90A_p073_11_3_2_testing_the_instantiate_function_001

## Evidence text
11.3.2 Testing the Instantiate Function

Known-answer tests on the instantiate function shall use a security strength that will be available during normal operations. If prediction resistance has been implemented, the prediction_resistance_flag shall also be used. A representative fixed value and length of the entropy_input, nonce and personalization_string (if supported) shall be used; the value of the entropy_input used during testing shall not be intentionally reused during normal operations (either by the instantiate or the reseed functions). If the values used during the test produce the expected results, then the instantiate function may be used during normal operation. An implementation should provide a capability to test the instantiate function on demand.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 11.3.2 Testing the Instantiate Function. It supports [[11.3.2_Testing_the_Instantiate_Function|11.3.2 Testing the Instantiate Function]].

## Relations
- Parent: [[11.3.2_Testing_the_Instantiate_Function|11.3.2 Testing the Instantiate Function]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[11.3.2_Testing_the_Instantiate_Function|11.3.2 Testing the Instantiate Function]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[11.3.2_Testing_the_Instantiate_Function|11.3.2 Testing the Instantiate Function]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[11.3.2_Testing_the_Instantiate_Function|11.3.2 Testing the Instantiate Function]]

## Incoming edges
- [[11.3.2_Testing_the_Instantiate_Function|11.3.2 Testing the Instantiate Function]] -> `evidenced_by`
- [[11.3.2_Testing_the_Instantiate_Function|11.3.2 Testing the Instantiate Function]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
