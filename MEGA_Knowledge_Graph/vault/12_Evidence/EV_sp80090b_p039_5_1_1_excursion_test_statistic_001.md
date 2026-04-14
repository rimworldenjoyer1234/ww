---
id: evidence-sp90b-section-5-1-1-excursion-test-statistic
title: EV_sp80090b_p039_5_1_1_excursion_test_statistic_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 39
page_end: 39
section_refs:
  - 5.1.1 Excursion Test Statistic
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
  - 5.1.1 Excursion Test Statistic
---

# EV_sp80090b_p039_5_1_1_excursion_test_statistic_001

## Evidence text
5.1.1 Excursion Test Statistic

The excursion test statistic measures how far the running sum of sample values deviates from its average value at each point in the dataset. Given S = (s1,…, sL), the test statistic T is the largest deviation from the average and is calculated as follows:

1. Calculate the average of the sample values, i.e., 𝑋𝑋� = (s1 + s2 + … + sL) / L 2. For i = 1 to L Calculate di = | ∑𝑖𝑖𝑗𝑗=1 𝑠𝑠𝑗𝑗 − 𝑖𝑖 × 𝑋𝑋� |.

3. T = max (d1,…, dL). Example 1: Let the input sequence be S = (2, 15, 4, 10, 9). The average of the sample values is 8, and d1 = |2–8| = 6; d2 = |(2+15) – (2×8)| = 1; d3 = |(2+15+4) – (3×8)| = 3; d4 = |(2+15+4+10) – (4×8)| = 1; and d5 = |(2+15+4+10+9) – (5×8)| = 0. Then, T = max(6, 1, 3, 1, 0) = 6.

Handling binary data: The test can be applied to binary data, and no additional conversion steps are required.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.1.1 Excursion Test Statistic. It supports [[SP800-90B_5.1.1_Excursion_Test_Statistic|5.1.1 Excursion Test Statistic]].

## Relations
- Parent: [[SP800-90B_5.1.1_Excursion_Test_Statistic|5.1.1 Excursion Test Statistic]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.1.1_Excursion_Test_Statistic|5.1.1 Excursion Test Statistic]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.1.1_Excursion_Test_Statistic|5.1.1 Excursion Test Statistic]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.1.1_Excursion_Test_Statistic|5.1.1 Excursion Test Statistic]]

## Incoming edges
- [[SP800-90B_5.1.1_Excursion_Test_Statistic|5.1.1 Excursion Test Statistic]] -> `evidenced_by`
- [[SP800-90B_5.1.1_Excursion_Test_Statistic|5.1.1 Excursion Test Statistic]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
