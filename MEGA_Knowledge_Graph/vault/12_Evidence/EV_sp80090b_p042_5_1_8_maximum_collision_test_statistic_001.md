---
id: evidence-sp90b-section-5-1-8-maximum-collision-test-statistic
title: EV_sp80090b_p042_5_1_8_maximum_collision_test_statistic_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 42
page_end: 42
section_refs:
  - 5.1.8 Maximum Collision Test Statistic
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
  - 5.1.8 Maximum Collision Test Statistic
---

# EV_sp80090b_p042_5_1_8_maximum_collision_test_statistic_001

## Evidence text
5.1.8 Maximum Collision Test Statistic

The maximum collision test statistic counts the number of successive sample values until a duplicate is found. The maximum collision test statistic is calculated as follows:

1. Let C be a list of the number of samples observed to find two occurrences of the same value in the input sequence S = (s1, …, sL). C is initially empty. 2. Let i = 1. 3. While i < L a. Find the smallest j such that (si,…, si+j-1) contains two identical values. If no such j exists, break out of the while loop. b. Add j to the list C. c. i=i+j. 4. The test statistic T is the maximum value in the list C. Example 8: Let the input data be (2, 1, 1, 2, 0, 1, 0, 1, 1, 2). C = [3,4,2] is computed as in Example 7. T = max(3,4,2) = 4.

Handling binary data: To test binary input data, first apply Conversion II to the input sequence.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.1.8 Maximum Collision Test Statistic. It supports [[SP800-90B_5.1.8_Maximum_Collision_Test_Statistic|5.1.8 Maximum Collision Test Statistic]].

## Relations
- Parent: [[SP800-90B_5.1.8_Maximum_Collision_Test_Statistic|5.1.8 Maximum Collision Test Statistic]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.1.8_Maximum_Collision_Test_Statistic|5.1.8 Maximum Collision Test Statistic]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.1.8_Maximum_Collision_Test_Statistic|5.1.8 Maximum Collision Test Statistic]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.1.8_Maximum_Collision_Test_Statistic|5.1.8 Maximum Collision Test Statistic]]

## Incoming edges
- [[SP800-90B_5.1.8_Maximum_Collision_Test_Statistic|5.1.8 Maximum Collision Test Statistic]] -> `evidenced_by`
- [[SP800-90B_5.1.8_Maximum_Collision_Test_Statistic|5.1.8 Maximum Collision Test Statistic]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
