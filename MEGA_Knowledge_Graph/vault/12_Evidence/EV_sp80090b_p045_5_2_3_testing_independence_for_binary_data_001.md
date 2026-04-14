---
id: evidence-sp90b-section-5-2-3-testing-independence-for-binary-data
title: EV_sp80090b_p045_5_2_3_testing_independence_for_binary_data_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 45
page_end: 46
section_refs:
  - 5.2.3 Testing Independence for Binary Data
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
  - 5.2.3 Testing Independence for Binary Data
---

# EV_sp80090b_p045_5_2_3_testing_independence_for_binary_data_001

## Evidence text
5.2.3 Testing Independence for Binary Data

This test checks the independence assumption for binary data. A chi-square test for independence between adjacent bits could be used, but its power is limited, due to the small output space (i.e., the use of binary inputs). A more powerful check can be achieved by comparing the frequencies of m-bit tuples to their expected values that are calculated by multiplying the probabilities of each successive bit, i.e., assuming that the samples are independent. If nearby bits are not independent, then the expected probabilities of m-bit tuples derived from their bit probabilities will be biased for the whole dataset, and a chi-square test statistic will be much larger than expected.

Given the input binary data S = (s1, …, sL), the length of the tuples, m, is determined as follows: # 0′s in 𝑆𝑆 1. Let p0 and p1 be the proportion of zeroes and ones in S, respectively, i.e., 𝑝𝑝0 = 𝐿𝐿 , # 1′s in 𝑆𝑆 and 𝑝𝑝1 = 𝐿𝐿 . 𝐿𝐿 2. Find the maximum integer m such that min(𝑝𝑝0 , 𝑝𝑝1 )𝑚𝑚 �𝑚𝑚� ≥ 5. If m is greater than 11, set

m = 11. If m is 1, the test fails. For example, for p0 = 0.14, p1 = 0.86, and L = 1000, m = 2. The test is applied if m ≥ 2.

1. Initialize T to 0. 2. Partition S into non-overlapping m-bit blocks, denoted as 𝐵𝐵 = (𝐵𝐵1,…, 𝐵𝐵� 𝐿𝐿 � ). If L is not a 𝑚𝑚 multiple of m, discard the remaining bits. 3. For each possible m-bit tuple (a1, a2, …, am) a. Let o be the number of times that the pattern (a1, a2, …, am) occurs in the input B. b. Let w be the number of ones in (a1, a2, …, am). 𝐿𝐿 c. Let e = 𝑝𝑝1𝑤𝑤 (𝑝𝑝0 )𝑚𝑚−𝑤𝑤 �𝑚𝑚�. (𝑜𝑜−𝑒𝑒)2 d. T = T + . 𝑒𝑒

The test fails if the test statistic T is greater than the critical value of chi-square with 2m–2 degrees of freedom, when the type I error is chosen as 0.001.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.2.3 Testing Independence for Binary Data. It supports [[SP800-90B_5.2.3_Testing_Independence_for_Binary_Data|5.2.3 Testing Independence for Binary Data]].

## Relations
- Parent: [[SP800-90B_5.2.3_Testing_Independence_for_Binary_Data|5.2.3 Testing Independence for Binary Data]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.2.3_Testing_Independence_for_Binary_Data|5.2.3 Testing Independence for Binary Data]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.2.3_Testing_Independence_for_Binary_Data|5.2.3 Testing Independence for Binary Data]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.2.3_Testing_Independence_for_Binary_Data|5.2.3 Testing Independence for Binary Data]]

## Incoming edges
- [[SP800-90B_5.2.3_Testing_Independence_for_Binary_Data|5.2.3 Testing Independence for Binary Data]] -> `evidenced_by`
- [[SP800-90B_5.2.3_Testing_Independence_for_Binary_Data|5.2.3 Testing Independence for Binary Data]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
