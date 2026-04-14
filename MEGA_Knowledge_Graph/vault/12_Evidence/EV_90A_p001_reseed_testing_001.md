---
id: evidence-sp90a-procedure-reseed-testing
title: EV_90A_p001_reseed_testing_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 1
page_end: 1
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
  - Reseed Testing
---

# EV_90A_p001_reseed_testing_001

## Evidence text
11.3.4 Testing the Reseed Function

Known-answer testing of the reseed function shall use the security_strength in the internal state of the (testing) instantiation to be reseeded. A representative value of the entropy_input and additional_input (if supported) shall be used (see Sections 8.3 and 10). If prediction resistance for the reseed function is supported, then the use of the prediction_resistance_request parameter shall be tested. If the values used during the test produce the expected results, then the reseed function may be used during normal operation. An implementation should provide a capability to test the reseed function on demand.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 11.3.4 Testing the Reseed Function. It supports [[Reseed_Testing|Reseed Testing]].

## Relations
- Parent: [[11.3.4_Testing_the_Reseed_Function|11.3.4 Testing the Reseed Function]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[Reseed_Testing|Reseed Testing]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Reseed_Testing|Reseed Testing]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Reseed_Testing|Reseed Testing]]

## Incoming edges
- [[Reseed_Testing|Reseed Testing]] -> `evidenced_by`
- [[11.3.4_Testing_the_Reseed_Function|11.3.4 Testing the Reseed Function]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
