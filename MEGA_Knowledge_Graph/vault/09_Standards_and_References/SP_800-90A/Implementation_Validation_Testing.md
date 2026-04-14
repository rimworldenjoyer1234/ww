---
id: sp90a-procedure-implementation-validation-testing
title: Implementation Validation Testing
type: procedure
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 72
page_end: 72
section_refs:
  - 11.2 Implementation Validation Testing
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

# Implementation Validation Testing

## Definition
11.2 Implementation Validation Testing

A DRBG mechanism shall be tested for conformance to this Recommendation. A DRBG mechanism shall be designed to be tested to ensure that the product is correctly implemented. A testing interface shall be available for this purpose in order to allow the insertion of input and the extraction of output for testing. Implementations to be validated shall include the following: - The documentation specified in Section 11.1. - Any documentation or results required in derived test requirements. All DRBG functions included in an implementation shall be tested, including the health test functionality. The error handling of all implemented DRBG functions will be tested. See Section 11.4 for expected error handling behavior. Note that when the uninstantiate function is tested, testing shall demonstrate that the internal state has been zeroized.

## Role in Source Document
This procedure is grounded in SP 800-90A Rev. 1 and traced to 11.2 Implementation Validation Testing.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p072_implementation_validation_testing_001]]

## Evidence
- Pages 72 to 72: 11.2 Implementation Validation Testing A DRBG mechanism shall be tested for conformance to this Recommendation. A DRBG mechanism shall be designed to be tested to ensure that the product is correctly implemented. A testing interface shall be available for this purpose in order to allow the insertion of input and the extraction of output for testing. Implementations to be validated shall include the following: - The documentation specified in Section 11.1. - Any documentation or results required in derived test requirements. All DRBG functions included in an implementation shall be tested, i...
- Evidence notes: [[EV_90A_p072_implementation_validation_testing_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[11.2_Implementation_Validation_Testing|11.2 Implementation Validation Testing]]
- `evidenced_by` -> [[EV_90A_p072_implementation_validation_testing_001]]

## Incoming edges
- [[11.2_Implementation_Validation_Testing|11.2 Implementation Validation Testing]] -> `defines`
- [[EV_90A_p072_implementation_validation_testing_001]] -> `references`
