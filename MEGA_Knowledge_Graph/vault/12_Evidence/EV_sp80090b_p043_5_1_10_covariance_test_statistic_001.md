---
id: evidence-sp90b-section-5-1-10-covariance-test-statistic
title: EV_sp80090b_p043_5_1_10_covariance_test_statistic_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 43
page_end: 43
section_refs:
  - 5.1.10 Covariance Test Statistic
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
  - 5.1.10 Covariance Test Statistic
---

# EV_sp80090b_p043_5_1_10_covariance_test_statistic_001

## Evidence text
5.1.10 Covariance Test Statistic

The covariance test measures the strength of the lagged correlation. The test takes a lag value p < L as input. The test statistic is calculated as follows:

1. Initialize T to zero. 2. For i = 1 to L – p T=T+(s i ×s i + p ).

Example 10: Let the input data be (5, 2, 6, 10, 12, 3, 1), and let p be 2. T is calculated as (5×6) + (2×10) + (6×12) + (10×3) + (12×1) = 164.

Handling binary data: To test binary input data, first apply Conversion I to the input sequence.

The test is repeated for five different values of p: 1, 2, 8, 16, and 32.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.1.10 Covariance Test Statistic. It supports [[SP800-90B_5.1.10_Covariance_Test_Statistic|5.1.10 Covariance Test Statistic]].

## Relations
- Parent: [[SP800-90B_5.1.10_Covariance_Test_Statistic|5.1.10 Covariance Test Statistic]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.1.10_Covariance_Test_Statistic|5.1.10 Covariance Test Statistic]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.1.10_Covariance_Test_Statistic|5.1.10 Covariance Test Statistic]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.1.10_Covariance_Test_Statistic|5.1.10 Covariance Test Statistic]]

## Incoming edges
- [[SP800-90B_5.1.10_Covariance_Test_Statistic|5.1.10 Covariance Test Statistic]] -> `evidenced_by`
- [[SP800-90B_5.1.10_Covariance_Test_Statistic|5.1.10 Covariance Test Statistic]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
