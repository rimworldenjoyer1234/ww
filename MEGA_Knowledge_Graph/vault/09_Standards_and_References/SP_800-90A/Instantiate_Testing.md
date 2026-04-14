---
id: sp90a-procedure-instantiate-testing
title: Instantiate Testing
type: procedure
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: null
page_end: null
section_refs:
  - 11.3.2 Testing the Instantiate Function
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

# Instantiate Testing

## Definition
11.3.2 Testing the Instantiate Function

Known-answer tests on the instantiate function shall use a security strength that will be available during normal operations. If prediction resistance has been implemented, the prediction_resistance_flag shall also be used. A representative fixed value and length of the entropy_input, nonce and personalization_string (if supported) shall be used; the value of the entropy_input used during testing shall not be intentionally reused during normal operations (either by the instantiate or the reseed functions). If the values used during the test produce the expected results, then the instantiate function may be used during normal operation. An implementation should provide a capability to test the instantiate function on demand.

## Role in Source Document
This procedure is grounded in SP 800-90A Rev. 1 and traced to 11.3.2 Testing the Instantiate Function.

## Relations
- Parent: [[Health_Testing|Health Testing]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p001_instantiate_testing_001]]

## Evidence
- Pages None to None: 11.3.2 Testing the Instantiate Function Known-answer tests on the instantiate function shall use a security strength that will be available during normal operations. If prediction resistance has been implemented, the prediction_resistance_flag shall also be used. A representative fixed value and length of the entropy_input, nonce and personalization_string (if supported) shall be used; the value of the entropy_input used during testing shall not be intentionally reused during normal operations (either by the instantiate or the reseed functions). If the values used during the test produce th...
- Evidence notes: [[EV_90A_p001_instantiate_testing_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[11.3.2_Testing_the_Instantiate_Function|11.3.2 Testing the Instantiate Function]]
- `evidenced_by` -> [[EV_90A_p001_instantiate_testing_001]]

## Incoming edges
- [[11.3.2_Testing_the_Instantiate_Function|11.3.2 Testing the Instantiate Function]] -> `defines`
- [[Health_Testing|Health Testing]] -> `includes`
- [[EV_90A_p001_instantiate_testing_001]] -> `references`
