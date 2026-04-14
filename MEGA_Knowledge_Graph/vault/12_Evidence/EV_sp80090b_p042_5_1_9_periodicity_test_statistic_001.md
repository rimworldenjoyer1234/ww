---
id: evidence-sp90b-section-5-1-9-periodicity-test-statistic
title: EV_sp80090b_p042_5_1_9_periodicity_test_statistic_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 42
page_end: 42
section_refs:
  - 5.1.9 Periodicity Test Statistic
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 5.1.9 Periodicity Test Statistic
---

# EV_sp80090b_p042_5_1_9_periodicity_test_statistic_001

## Evidence text
5.1.9 Periodicity Test Statistic

The periodicity test aims to determine the number of periodic structures in the data. The test takes a lag parameter p as input, where p < L, and the test statistic T is calculated as follows:

1. Initialize T to zero. 2. For i = 1 to L − p If (si = si+p), increment T by one.

Example 9: Let the input data be (2, 1, 2, 1, 0, 1, 0, 1, 1, 2), and let p = 2. Since si = si+p for five values of i (1, 2, 4, 5 and 6), T = 5.

Handling binary data: To test binary input data, first apply Conversion I to the input sequence.

The test is repeated for five different values of p: 1, 2, 8, 16, and 32.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.1.9 Periodicity Test Statistic. It supports [[SP800-90B_5.1.9_Periodicity_Test_Statistic|5.1.9 Periodicity Test Statistic]].

## Relations
- Parent: [[SP800-90B_5.1.9_Periodicity_Test_Statistic|5.1.9 Periodicity Test Statistic]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.1.9_Periodicity_Test_Statistic|5.1.9 Periodicity Test Statistic]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.1.9_Periodicity_Test_Statistic|5.1.9 Periodicity Test Statistic]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.1.9_Periodicity_Test_Statistic|5.1.9 Periodicity Test Statistic]]

## Incoming edges
- [[SP800-90B_5.1.9_Periodicity_Test_Statistic|5.1.9 Periodicity Test Statistic]] -> `evidenced_by`
- [[SP800-90B_5.1.9_Periodicity_Test_Statistic|5.1.9 Periodicity Test Statistic]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
