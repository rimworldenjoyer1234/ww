---
id: sp90a-procedure-generate-testing
title: Generate Testing
type: procedure
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: null
page_end: null
section_refs:
  - 11.3.3 Testing the Generate Function
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - procedure
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Generate Testing

## Definition
11.3.3 Testing the Generate Function

During generate-function testing, a representative fixed value and length for the requested_number_of_bits and additional_input (if supported) shall be used. If prediction resistance is supported, then the use of the prediction_resistance_request parameter shall be tested. If the values used during the test produce the expected results, then the generate function may be used during normal operation. Bits generated during health testing shall not be output as pseudorandom bits. An implementation should provide a capability to test the generate function on demand. In addition to testing the generate function before first use (see Section 11.3.1), known-answer tests should be performed at reasonable intervals, as defined by the implementer.

## Role in Source Document
This procedure is grounded in SP 800-90A Rev. 1 and traced to 11.3.3 Testing the Generate Function.

## Relations
- Parent: [[Health_Testing|Health Testing]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p001_generate_testing_001]]

## Evidence
- Pages None to None: 11.3.3 Testing the Generate Function During generate-function testing, a representative fixed value and length for the requested_number_of_bits and additional_input (if supported) shall be used. If prediction resistance is supported, then the use of the prediction_resistance_request parameter shall be tested. If the values used during the test produce the expected results, then the generate function may be used during normal operation. Bits generated during health testing shall not be output as pseudorandom bits. An implementation should provide a capability to test the generate function on...
- Evidence notes: [[EV_90A_p001_generate_testing_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[11.3.3_Testing_the_Generate_Function|11.3.3 Testing the Generate Function]]
- `evidenced_by` -> [[EV_90A_p001_generate_testing_001]]

## Incoming edges
- [[11.3.3_Testing_the_Generate_Function|11.3.3 Testing the Generate Function]] -> `defines`
- [[Health_Testing|Health Testing]] -> `includes`
- [[EV_90A_p001_generate_testing_001]] -> `references`
