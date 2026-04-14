---
id: sp90a-procedure-health-testing
title: Health Testing
type: procedure
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 14
page_end: 14
section_refs:
  - 11.3 Health Testing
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

# Health Testing

## Definition
11.3 Health Testing

A DRBG implementation shall perform self-tests to obtain assurance that the DRBG continues to operate as designed and implemented (health testing). The testing function(s) within a DRBG mechanism boundary (or sub-boundary) shall test each DRBG mechanism function within that boundary (or sub-boundary), with the possible exception of the health test function itself. A DRBG implementation may optionally perform other self-tests for DRBG functionality in addition to the tests specified in this Recommendation. The testing of the error handling capability is not required during the conduct of health tests. However, errors encountered during health testing shall be handled as discussed in Section 11.4.2. All data output from the DRBG mechanism boundary (or sub-boundary) shall be inhibited while these tests are performed. The results from known-answer-tests (see Section 11.3.1) shall not be output as random bits during normal operation.

11.3.1 Known Answer Testing

Known-answer testing shall be conducted as specified below. A known-answer test involves operating the DRBG mechanism with data for which the correct output is already known, and determining if the calculated output equals the expected output (the known answer). The test fails if the calculated output does not equal the known answer. In this case, the DRBG mechanism shall enter an error state and output an error indicator (see Section 11.4). Generalized known-answer testing is specified in Sections 11.3.2 through 11.3.5. With the possible exception of the health test function itself, testing shall be performed on all implemented DRBG mechanism functions within a DRBG boundary (if all functions are in the same device) or sub-boundary (if functions are distributed) (see Section 8.5). Documentation shall be provided that addresses the continued integrity of the health tests (see Section 11.1). Known-answer tests shall be conducted on each DRBG function within a boundary or sub- boundary prior to the first use of that DRBG (e.g., during the power-on self-testing sequence).

11.3.2 Testing the Instantiate Function

Known-answer tests on the instantiate function shall use a security strength that will be available during normal operations. If prediction resistance has been implemented, the prediction_resistance_flag shall also be used. A representative fixed value and length of the entropy_input, nonce and personalization_string (if supported) shall be used; the value of the entropy_input used during testing shall not be intentionally reused during normal operations (either by the instantiate or the reseed functions). If the values used during the test produce the expected results, then the instantiate function may be used during normal operation. An implementation should provide a capability to test the instantiate function on demand. 11.3.3 Testing the Generate Function

During generate-function testing, a representative fixed value and length for the requested_number_of_bits

## Role in Source Document
This procedure is grounded in SP 800-90A Rev. 1 and traced to 11.3 Health Testing.

## Relations
- Parent: None recorded.
- Children: [[Generate_Testing|Generate Testing]], [[Instantiate_Testing|Instantiate Testing]], [[Known_Answer_Testing|Known Answer Testing]], [[Reseed_Testing|Reseed Testing]], [[Uninstantiate_Testing|Uninstantiate Testing]]
- Related concepts: [[SP800-90B_Health_Tests|Health Tests]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p014_health_testing_001]]

## Evidence
- Pages 14 to 14: 11.3 Health Testing A DRBG implementation shall perform self-tests to obtain assurance that the DRBG continues to operate as designed and implemented (health testing). The testing function(s) within a DRBG mechanism boundary (or sub-boundary) shall test each DRBG mechanism function within that boundary (or sub-boundary), with the possible exception of the health test function itself. A DRBG implementation may optionally perform other self-tests for DRBG functionality in addition to the tests specified in this Recommendation. The testing of the error handling capability is not required durin...
- Evidence notes: [[EV_90A_p014_health_testing_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[11.3_Health_Testing|11.3 Health Testing]]
- `evidenced_by` -> [[EV_90A_p014_health_testing_001]]
- `includes` -> [[Generate_Testing|Generate Testing]]
- `includes` -> [[Instantiate_Testing|Instantiate Testing]]
- `includes` -> [[Known_Answer_Testing|Known Answer Testing]]
- `includes` -> [[Reseed_Testing|Reseed Testing]]
- `includes` -> [[Uninstantiate_Testing|Uninstantiate Testing]]
- `is_distinct_from` -> [[SP800-90B_Health_Tests|Health Tests]]

## Incoming edges
- [[11.3_Health_Testing|11.3 Health Testing]] -> `defines`
- [[EV_90A_p014_health_testing_001]] -> `references`
