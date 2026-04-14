---
id: evidence-sp90a-section-11-3-3-testing-the-generate-function
title: EV_90A_p073_11_3_3_testing_the_generate_function_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 73
page_end: 74
section_refs:
  - 11.3.3 Testing the Generate Function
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
  - 11.3.3 Testing the Generate Function
---

# EV_90A_p073_11_3_3_testing_the_generate_function_001

## Evidence text
11.3.3 Testing the Generate Function

During generate-function testing, a representative fixed value and length for the requested_number_of_bits and additional_input (if supported) shall be used. If prediction resistance is supported, then the use of the prediction_resistance_request parameter shall be tested. If the values used during the test produce the expected results, then the generate function may be used during normal operation. Bits generated during health testing shall not be output as pseudorandom bits. An implementation should provide a capability to test the generate function on demand. In addition to testing the generate function before first use (see Section 11.3.1), known-answer tests should be performed at reasonable intervals, as defined by the implementer.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 11.3.3 Testing the Generate Function. It supports [[11.3.3_Testing_the_Generate_Function|11.3.3 Testing the Generate Function]].

## Relations
- Parent: [[11.3.3_Testing_the_Generate_Function|11.3.3 Testing the Generate Function]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[11.3.3_Testing_the_Generate_Function|11.3.3 Testing the Generate Function]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[11.3.3_Testing_the_Generate_Function|11.3.3 Testing the Generate Function]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[11.3.3_Testing_the_Generate_Function|11.3.3 Testing the Generate Function]]

## Incoming edges
- [[11.3.3_Testing_the_Generate_Function|11.3.3 Testing the Generate Function]] -> `evidenced_by`
- [[11.3.3_Testing_the_Generate_Function|11.3.3 Testing the Generate Function]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
