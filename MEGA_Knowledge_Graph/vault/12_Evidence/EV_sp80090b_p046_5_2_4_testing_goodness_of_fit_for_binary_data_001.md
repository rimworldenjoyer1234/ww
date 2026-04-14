---
id: evidence-sp90b-section-5-2-4-testing-goodness-of-fit-for-binary-data
title: EV_sp80090b_p046_5_2_4_testing_goodness_of_fit_for_binary_data_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 46
page_end: 47
section_refs:
  - 5.2.4 Testing Goodness-of-fit for Binary Data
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
  - 5.2.4 Testing Goodness-of-fit for Binary Data
---

# EV_sp80090b_p046_5_2_4_testing_goodness_of_fit_for_binary_data_001

## Evidence text
5.2.4 Testing Goodness-of-fit for Binary Data

This test checks the distribution of the number of ones in non-overlapping intervals of the input data to determine whether the distribution of the ones remains the same throughout the sequence. Given the input binary data S = (s1, …, sL), the test description is as follows:

1. Let p be the proportion of ones in the entire sequence S, i.e., p = (the number of ones in S)/ L. 𝐿𝐿 2. Partition S into ten non-overlapping subsets of length �10�, where 𝑆𝑆𝑑𝑑 = (𝑠𝑠𝑑𝑑⌊𝐿𝐿/10⌋+1 , … , 𝑠𝑠(𝑑𝑑+1)⌊𝐿𝐿/10⌋ ) for d = 0, …, 9. If L is not a multiple of 10, the remaining bits are discarded. 3. Initialize T to 0. 4. Let the expected number of zeros and ones in each sub-sequence Sd be 𝐿𝐿 𝑒𝑒0 = (1 − 𝑝𝑝) � �, 𝐿𝐿 𝑒𝑒1 = 𝑝𝑝 � �, respectively. 5. For d = 0 to 9 a. Let 𝑜𝑜0 and 𝑜𝑜1 be the number of zeros and ones in 𝑆𝑆𝑑𝑑 , respectively. (𝑜𝑜0 −𝑒𝑒0 )2 (𝑜𝑜1 −𝑒𝑒1 )2 b. T = T + + . 𝑒𝑒0 𝑒𝑒1

T is a chi-square random variable with nine degrees of freedom. The test fails if T is larger than the critical value at 0.001, which is 27.887.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.2.4 Testing Goodness-of-fit for Binary Data. It supports [[SP800-90B_5.2.4_Testing_Goodness-of-fit_for_Binary_Data|5.2.4 Testing Goodness-of-fit for Binary Data]].

## Relations
- Parent: [[SP800-90B_5.2.4_Testing_Goodness-of-fit_for_Binary_Data|5.2.4 Testing Goodness-of-fit for Binary Data]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.2.4_Testing_Goodness-of-fit_for_Binary_Data|5.2.4 Testing Goodness-of-fit for Binary Data]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.2.4_Testing_Goodness-of-fit_for_Binary_Data|5.2.4 Testing Goodness-of-fit for Binary Data]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.2.4_Testing_Goodness-of-fit_for_Binary_Data|5.2.4 Testing Goodness-of-fit for Binary Data]]

## Incoming edges
- [[SP800-90B_5.2.4_Testing_Goodness-of-fit_for_Binary_Data|5.2.4 Testing Goodness-of-fit for Binary Data]] -> `evidenced_by`
- [[SP800-90B_5.2.4_Testing_Goodness-of-fit_for_Binary_Data|5.2.4 Testing Goodness-of-fit for Binary Data]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
