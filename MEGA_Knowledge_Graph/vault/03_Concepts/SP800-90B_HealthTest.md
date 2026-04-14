---
id: sp90b-concept-healthtest
title: HealthTest
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 14
page_end: 14
section_refs:
  - "2.3.3 HealthTest: An Interface to the Entropy Source"
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# HealthTest

## Definition
2.3.3 HealthTest: An Interface to the Entropy Source

A HealthTest call is a request to the entropy source to conduct a test of its health. Note that it may not be necessary to include a separate HealthTest interface if the execution of the tests can be initiated in another manner that is acceptable to FIPS 140 [FIPS140] validation. HealthTest Input: type_of_test_requested: A bitstring that indicates the type or suite of tests to be performed (this may vary from one entropy source to another). Output: status: A Boolean value that is TRUE if the entropy source passed the requested test, and is FALSE otherwise.

## Role in Source Document
This concept is grounded in SP 800-90B and traced to 2.3.3 HealthTest: An Interface to the Entropy Source.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[SP800-90B_Health_Tests|Health Tests]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p014_healthtest_001]]

## Evidence
- Pages 14 to 14: 2.3.3 HealthTest: An Interface to the Entropy Source A HealthTest call is a request to the entropy source to conduct a test of its health. Note that it may not be necessary to include a separate HealthTest interface if the execution of the tests can be initiated in another manner that is acceptable to FIPS 140 [FIPS140] validation. HealthTest Input: type_of_test_requested: A bitstring that indicates the type or suite of tests to be performed (this may vary from one entropy source to another). Output: status: A Boolean value that is TRUE if the entropy source passed the requested test, and i...
- Evidence notes: [[EV_sp80090b_p014_healthtest_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_2.3.3_HealthTest_An_Interface_to_the_Entropy_Source|2.3.3 HealthTest: An Interface to the Entropy Source]]
- `evidenced_by` -> [[EV_sp80090b_p014_healthtest_001]]
- `uses` -> [[SP800-90B_Health_Tests|Health Tests]]

## Incoming edges
- [[SP800-90B_2.3.3_HealthTest_An_Interface_to_the_Entropy_Source|2.3.3 HealthTest: An Interface to the Entropy Source]] -> `defines`
- [[EV_sp80090b_p014_healthtest_001]] -> `references`
