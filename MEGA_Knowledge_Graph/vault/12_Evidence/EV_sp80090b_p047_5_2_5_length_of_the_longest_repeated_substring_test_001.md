---
id: evidence-sp90b-section-5-2-5-length-of-the-longest-repeated-substring-test
title: EV_sp80090b_p047_5_2_5_length_of_the_longest_repeated_substring_test_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 47
page_end: 47
section_refs:
  - 5.2.5 Length of the Longest Repeated Substring Test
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
  - 5.2.5 Length of the Longest Repeated Substring Test
---

# EV_sp80090b_p047_5_2_5_length_of_the_longest_repeated_substring_test_001

## Evidence text
5.2.5 Length of the Longest Repeated Substring Test

This test checks the IID assumption using the length of the longest repeated substring. If this length is significantly longer than the expected value, then the test invalidates the IID assumption. The test can be applied to binary and non-binary inputs.

Given the input S = (s1, …, sL), where si ϵ A = {x1, …, xk}, number of 𝑥𝑥𝑖𝑖 in 𝑆𝑆 1. Find the proportion 𝑝𝑝𝑖𝑖 of each possible input value xi in S, i.e., 𝑝𝑝𝑖𝑖 = 𝐿𝐿 .

2. Calculate the collision probability as pcol = ∑𝑘𝑘𝑖𝑖=1 𝑝𝑝𝑖𝑖2 . 3. Find the length of the longest repeated substring W, i.e., find the largest W such that, for at least one i ≠ j, si = sj, si+1 = sj+1, ... , si+W-1 = sj+W-1. 4. The number of overlapping subsequences of length W in S is L–W+1, and the number of pairs 𝐿𝐿 − 𝑊𝑊 + 1 of overlapping subsequences is � �. 5. Let X be a binomially distributed random variable with parameters N=�𝐿𝐿 − 𝑊𝑊 + 1� and a probability of success pcolW. Calculate the probability that X is greater than or equal to 1, i.e., Pr (X ≥ 1) = 1− Pr (X = 0) = 1− (1− pcolW)N. The test fails if Pr (X ≥ 1) is less than 0.001.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.2.5 Length of the Longest Repeated Substring Test. It supports [[SP800-90B_5.2.5_Length_of_the_Longest_Repeated_Substring_Test|5.2.5 Length of the Longest Repeated Substring Test]].

## Relations
- Parent: [[SP800-90B_5.2.5_Length_of_the_Longest_Repeated_Substring_Test|5.2.5 Length of the Longest Repeated Substring Test]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.2.5_Length_of_the_Longest_Repeated_Substring_Test|5.2.5 Length of the Longest Repeated Substring Test]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.2.5_Length_of_the_Longest_Repeated_Substring_Test|5.2.5 Length of the Longest Repeated Substring Test]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.2.5_Length_of_the_Longest_Repeated_Substring_Test|5.2.5 Length of the Longest Repeated Substring Test]]

## Incoming edges
- [[SP800-90B_5.2.5_Length_of_the_Longest_Repeated_Substring_Test|5.2.5 Length of the Longest Repeated Substring Test]] -> `evidenced_by`
- [[SP800-90B_5.2.5_Length_of_the_Longest_Repeated_Substring_Test|5.2.5 Length of the Longest Repeated Substring Test]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
