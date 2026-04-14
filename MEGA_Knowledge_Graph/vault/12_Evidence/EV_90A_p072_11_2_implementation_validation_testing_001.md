---
id: evidence-sp90a-section-11-2-implementation-validation-testing
title: EV_90A_p072_11_2_implementation_validation_testing_001
type: evidence_chunk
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
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 11.2 Implementation Validation Testing
---

# EV_90A_p072_11_2_implementation_validation_testing_001

## Evidence text
11.2 Implementation Validation Testing

A DRBG mechanism shall be tested for conformance to this Recommendation. A DRBG mechanism shall be designed to be tested to ensure that the product is correctly implemented. A testing interface shall be available for this purpose in order to allow the insertion of input and the extraction of output for testing. Implementations to be validated shall include the following: - The documentation specified in Section 11.1. - Any documentation or results required in derived test requirements. All DRBG functions included in an implementation shall be tested, including the health test functionality. The error handling of all implemented DRBG functions will be tested. See Section 11.4 for expected error handling behavior. Note that when the uninstantiate function is tested, testing shall demonstrate that the internal state has been zeroized.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 11.2 Implementation Validation Testing. It supports [[11.2_Implementation_Validation_Testing|11.2 Implementation Validation Testing]].

## Relations
- Parent: [[11.2_Implementation_Validation_Testing|11.2 Implementation Validation Testing]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[11.2_Implementation_Validation_Testing|11.2 Implementation Validation Testing]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[11.2_Implementation_Validation_Testing|11.2 Implementation Validation Testing]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[11.2_Implementation_Validation_Testing|11.2 Implementation Validation Testing]]

## Incoming edges
- [[11.2_Implementation_Validation_Testing|11.2 Implementation Validation Testing]] -> `evidenced_by`
- [[11.2_Implementation_Validation_Testing|11.2 Implementation Validation Testing]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
