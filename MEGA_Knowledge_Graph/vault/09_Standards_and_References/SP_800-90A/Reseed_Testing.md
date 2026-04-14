---
id: sp90a-procedure-reseed-testing
title: Reseed Testing
type: procedure
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: null
page_end: null
section_refs:
  - 11.3.4 Testing the Reseed Function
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

# Reseed Testing

## Definition
11.3.4 Testing the Reseed Function

Known-answer testing of the reseed function shall use the security_strength in the internal state of the (testing) instantiation to be reseeded. A representative value of the entropy_input and additional_input (if supported) shall be used (see Sections 8.3 and 10). If prediction resistance for the reseed function is supported, then the use of the prediction_resistance_request parameter shall be tested. If the values used during the test produce the expected results, then the reseed function may be used during normal operation. An implementation should provide a capability to test the reseed function on demand.

## Role in Source Document
This procedure is grounded in SP 800-90A Rev. 1 and traced to 11.3.4 Testing the Reseed Function.

## Relations
- Parent: [[Health_Testing|Health Testing]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p001_reseed_testing_001]]

## Evidence
- Pages None to None: 11.3.4 Testing the Reseed Function Known-answer testing of the reseed function shall use the security_strength in the internal state of the (testing) instantiation to be reseeded. A representative value of the entropy_input and additional_input (if supported) shall be used (see Sections 8.3 and 10). If prediction resistance for the reseed function is supported, then the use of the prediction_resistance_request parameter shall be tested. If the values used during the test produce the expected results, then the reseed function may be used during normal operation. An implementation should prov...
- Evidence notes: [[EV_90A_p001_reseed_testing_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[11.3.4_Testing_the_Reseed_Function|11.3.4 Testing the Reseed Function]]
- `evidenced_by` -> [[EV_90A_p001_reseed_testing_001]]

## Incoming edges
- [[11.3.4_Testing_the_Reseed_Function|11.3.4 Testing the Reseed Function]] -> `defines`
- [[Health_Testing|Health Testing]] -> `includes`
- [[EV_90A_p001_reseed_testing_001]] -> `references`
