---
id: evidence-sp90a-section-11-3-health-testing
title: EV_90A_p072_11_3_health_testing_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 72
page_end: 74
section_refs:
  - 11.3 Health Testing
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
  - 11.3 Health Testing
---

# EV_90A_p072_11_3_health_testing_001

## Evidence text
11.3 Health Testing

A DRBG implementation shall perform self-tests to obtain assurance that the DRBG continues to operate as designed and implemented (health testing). The testing function(s) within a DRBG mechanism boundary (or sub-boundary) shall test each DRBG mechanism function within that boundary (or sub-boundary), with the possible exception of the health test function itself. A DRBG implementation may optionally perform other self-tests for DRBG functionality in addition to the tests specified in this Recommendation. The testing of the error handling capability is not required during the conduct of health tests. However, errors encountered during health testing shall be handled as discussed in Section 11.4.2. All data output from the DRBG mechanism boundary (or sub-boundary) shall be inhibited while these tests are performed. The results from known-answer-tests (see Section 11.3.1) shall not be output as random bits during normal operation.

11.3.1 Known Answer Testing

Known-answer testing shall be conducted as specified below. A known-answer test involves operating the DRBG mechanism with data for which the correct output is already known, and determining if the calculated output equals the expected output (the known answer). The test fails if the calculated output does not equal the known answer. In this case, the DRBG mechanism shall enter an error state and output an error indicator (see Section 11.4). Generalized known-answer testing is specified in Sections 11.3.2 through 11.3.5. With the possible exception of the health test function itself, testing shall be performed on all implemented DRBG mechanism functions within a DRBG boundary (if all functions are in the same device) or sub-boundary (if functions are distributed) (see Section 8.5). Documentation shall be provided that addresses the continued integrity of the health tests (see Section 11.1). Known-answer tests shall be conducted on each DRBG function within a boundary or sub- boundary prior t

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 11.3 Health Testing. It supports [[11.3_Health_Testing|11.3 Health Testing]].

## Relations
- Parent: [[11.3_Health_Testing|11.3 Health Testing]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[11.3_Health_Testing|11.3 Health Testing]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[11.3_Health_Testing|11.3 Health Testing]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[11.3_Health_Testing|11.3 Health Testing]]

## Incoming edges
- [[11.3_Health_Testing|11.3 Health Testing]] -> `evidenced_by`
- [[11.3_Health_Testing|11.3 Health Testing]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
