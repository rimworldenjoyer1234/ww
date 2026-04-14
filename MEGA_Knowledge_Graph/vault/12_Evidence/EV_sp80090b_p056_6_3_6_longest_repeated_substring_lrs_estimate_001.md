---
id: evidence-sp90b-section-6-3-6-longest-repeated-substring-lrs-estimate
title: EV_sp80090b_p056_6_3_6_longest_repeated_substring_lrs_estimate_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 56
page_end: 57
section_refs:
  - 6.3.6 Longest Repeated Substring (LRS) Estimate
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
  - 6.3.6 Longest Repeated Substring (LRS) Estimate
---

# EV_sp80090b_p056_6_3_6_longest_repeated_substring_lrs_estimate_001

## Evidence text
6.3.6 Longest Repeated Substring (LRS) Estimate

This method estimates the collision entropy (sampling without replacement) of the source, based on the number of repeated substrings (tuples) within the input dataset. Although this method estimates collision entropy (an upper bound on min-entropy), this estimate handles tuple sizes that are too large for the t-tuple estimate, and is therefore a complementary estimate.

Given the input S = (s1, …, sL), where si ϵ A = {x1, …, xk},

1. Find the smallest u such that the number of occurrences of the most common u-tuple in S is less than 35. 2. Find the largest v such that the number of occurrences of the most common v-tuple in S is at least 2, and the most common (v+1)-tuple in S occurs once. In other words, v is the largest length that a tuple repeat occurs. If v < u, this estimate cannot be computed. 3. For W = u to v, compute the estimated W-tuple collision probability ∑𝑖𝑖�𝐶𝐶2𝑖𝑖 � 𝑃𝑃𝑊𝑊 = , �𝐿𝐿−𝑊𝑊+1 � where Ci is the number of occurrences of the ith unique W-tuple. Compute the estimated average collision probability per string symbol as 𝑃𝑃𝑚𝑚𝑚𝑚𝑚𝑚,𝑊𝑊 = 𝑃𝑃𝑊𝑊 1/𝑊𝑊 . Let 𝑝𝑝̂ = max(𝑃𝑃𝑚𝑚𝑚𝑚𝑚𝑚,𝑢𝑢 , … , 𝑃𝑃𝑚𝑚𝑚𝑚𝑚𝑚,𝑣𝑣 ). 4. Calculate an upper bound on the probability of the most common value 𝑝𝑝𝑢𝑢 as

𝑝𝑝̂ (1 − 𝑝𝑝̂ ) 𝑝𝑝𝑢𝑢 = min �1, 𝑝𝑝̂ + 2.576� �, 𝐿𝐿 − 1

5. The entropy estimate is calculated as –log2 (𝑝𝑝𝑢𝑢 ). Example: For the purpose of this example, suppose that the cutoff is 3 instead of 35 in step 1. Suppose that S = (2, 2, 0, 1, 0, 2, 0, 1, 2, 1, 2, 0, 1, 2, 1, 0, 0, 1, 0, 0, 0), and L = 21. In step 1, u is calculated as 4, as the frequency of the most common 4-tuple is 2. In step 2, v is calculated as 5. After step 3, P4 = 0.0131, P5 = 0.0074, Pmax,4 = 0.3381, Pmax,5 = 0.3744, and 𝑝𝑝̂ = max(0.3381, 0.3744) = 0.3744. After step 4, 𝑝𝑝𝑢𝑢 = 0.6531. The min-entropy estimate is −log2

(0.6531) = 0.6146.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 6.3.6 Longest Repeated Substring (LRS) Estimate. It supports [[SP800-90B_6.3.6_Longest_Repeated_Substring_LRS_Estimate|6.3.6 Longest Repeated Substring (LRS) Estimate]].

## Relations
- Parent: [[SP800-90B_6.3.6_Longest_Repeated_Substring_LRS_Estimate|6.3.6 Longest Repeated Substring (LRS) Estimate]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_6.3.6_Longest_Repeated_Substring_LRS_Estimate|6.3.6 Longest Repeated Substring (LRS) Estimate]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_6.3.6_Longest_Repeated_Substring_LRS_Estimate|6.3.6 Longest Repeated Substring (LRS) Estimate]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_6.3.6_Longest_Repeated_Substring_LRS_Estimate|6.3.6 Longest Repeated Substring (LRS) Estimate]]

## Incoming edges
- [[SP800-90B_6.3.6_Longest_Repeated_Substring_LRS_Estimate|6.3.6 Longest Repeated Substring (LRS) Estimate]] -> `evidenced_by`
- [[SP800-90B_6.3.6_Longest_Repeated_Substring_LRS_Estimate|6.3.6 Longest Repeated Substring (LRS) Estimate]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
