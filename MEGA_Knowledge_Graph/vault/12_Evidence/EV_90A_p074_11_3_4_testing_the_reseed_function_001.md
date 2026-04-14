---
id: evidence-sp90a-section-11-3-4-testing-the-reseed-function
title: EV_90A_p074_11_3_4_testing_the_reseed_function_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 74
page_end: 74
section_refs:
  - 11.3.4 Testing the Reseed Function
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
  - 11.3.4 Testing the Reseed Function
---

# EV_90A_p074_11_3_4_testing_the_reseed_function_001

## Evidence text
11.3.4 Testing the Reseed Function

Known-answer testing of the reseed function shall use the security_strength in the internal state of the (testing) instantiation to be reseeded. A representative value of the entropy_input and additional_input (if supported) shall be used (see Sections 8.3 and 10). If prediction resistance for the reseed function is supported, then the use of the prediction_resistance_request parameter shall be tested. If the values used during the test produce the expected results, then the reseed function may be used during normal operation. An implementation should provide a capability to test the reseed function on demand.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 11.3.4 Testing the Reseed Function. It supports [[11.3.4_Testing_the_Reseed_Function|11.3.4 Testing the Reseed Function]].

## Relations
- Parent: [[11.3.4_Testing_the_Reseed_Function|11.3.4 Testing the Reseed Function]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[11.3.4_Testing_the_Reseed_Function|11.3.4 Testing the Reseed Function]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[11.3.4_Testing_the_Reseed_Function|11.3.4 Testing the Reseed Function]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[11.3.4_Testing_the_Reseed_Function|11.3.4 Testing the Reseed Function]]

## Incoming edges
- [[11.3.4_Testing_the_Reseed_Function|11.3.4 Testing the Reseed Function]] -> `evidenced_by`
- [[11.3.4_Testing_the_Reseed_Function|11.3.4 Testing the Reseed Function]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
