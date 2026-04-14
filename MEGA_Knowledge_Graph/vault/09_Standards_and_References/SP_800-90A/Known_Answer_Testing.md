---
id: sp90a-procedure-known-answer-testing
title: Known Answer Testing
type: procedure
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 73
page_end: 73
section_refs:
  - 11.3.1 Known Answer Testing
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

# Known Answer Testing

## Definition
11.3.1 Known Answer Testing

Known-answer testing shall be conducted as specified below. A known-answer test involves operating the DRBG mechanism with data for which the correct output is already known, and determining if the calculated output equals the expected output (the known answer). The test fails if the calculated output does not equal the known answer. In this case, the DRBG mechanism shall enter an error state and output an error indicator (see Section 11.4). Generalized known-answer testing is specified in Sections 11.3.2 through 11.3.5. With the possible exception of the health test function itself, testing shall be performed on all implemented DRBG mechanism functions within a DRBG boundary (if all functions are in the same device) or sub-boundary (if functions are distributed) (see Section 8.5). Documentation shall be provided that addresses the continued integrity of the health tests (see Section 11.1). Known-answer tests shall be conducted on each DRBG function within a boundary or sub- boundary prior to the first use of that DRBG (e.g., during the power-on self-testing sequence).

## Role in Source Document
This procedure is grounded in SP 800-90A Rev. 1 and traced to 11.3.1 Known Answer Testing.

## Relations
- Parent: [[Health_Testing|Health Testing]]
- Children: None recorded.
- Related concepts: [[Generate_Function|Generate Function]], [[Instantiate_Function|Instantiate Function]], [[Reseed_Function|Reseed Function]], [[Uninstantiate_Function|Uninstantiate Function]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p073_known_answer_testing_001]]

## Evidence
- Pages 73 to 73: 11.3.1 Known Answer Testing Known-answer testing shall be conducted as specified below. A known-answer test involves operating the DRBG mechanism with data for which the correct output is already known, and determining if the calculated output equals the expected output (the known answer). The test fails if the calculated output does not equal the known answer. In this case, the DRBG mechanism shall enter an error state and output an error indicator (see Section 11.4). Generalized known-answer testing is specified in Sections 11.3.2 through 11.3.5. With the possible exception of the health...
- Evidence notes: [[EV_90A_p073_known_answer_testing_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[11.3.1_Known_Answer_Testing|11.3.1 Known Answer Testing]]
- `evidenced_by` -> [[EV_90A_p073_known_answer_testing_001]]
- `tests` -> [[Generate_Function|Generate Function]]
- `tests` -> [[Instantiate_Function|Instantiate Function]]
- `tests` -> [[Reseed_Function|Reseed Function]]
- `tests` -> [[Uninstantiate_Function|Uninstantiate Function]]

## Incoming edges
- [[11.3.1_Known_Answer_Testing|11.3.1 Known Answer Testing]] -> `defines`
- [[Health_Testing|Health Testing]] -> `includes`
- [[EV_90A_p073_known_answer_testing_001]] -> `references`
