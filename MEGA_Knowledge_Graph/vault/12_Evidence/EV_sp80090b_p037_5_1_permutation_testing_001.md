---
id: evidence-sp90b-section-5-1-permutation-testing
title: EV_sp80090b_p037_5_1_permutation_testing_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 37
page_end: 43
section_refs:
  - 5.1 Permutation Testing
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
  - 5.1 Permutation Testing
---

# EV_sp80090b_p037_5_1_permutation_testing_001

## Evidence text
5.1 Permutation Testing

Permutation testing is a way to test a statistical hypothesis in which the actual value of the test statistic is compared to a reference distribution that is inferred from the input data, rather than a standard statistical distribution. The general approach of permutation testing is to generate 10 000 permutations of the dataset, computing a test statistic for each permutation and comparing the result with a test statistic computed on the original dataset; the process is listed in Figure 4. This is repeated for each of the test statistics described in Sections 5.1.1 – 5.1.11. The shuffle algorithm of step 2.1 is provided in Figure 5.

Input: S = (s1,…, sL)

Output: Decision on the IID assumption

1. For each test i 1.1. Assign the counters Ci,0 and Ci,1 to zero. 1.2. Calculate the test statistic Ti on S. 2. For j = 1 to 10 000 2.1. Permute S using the Fisher-Yates shuffle algorithm. 2.2. For each test i 2.2.1. Calculate the test statistic T on the permuted data. 2.2.2. If (T > Ti), increment Ci,0. If (T = Ti), increment Ci,1. 3. If ((Ci,0+Ci,1≤5) or (Ci,0 ≥ 9995)) for any i, reject the IID assumption; else, assume that the noise source outputs are IID. Figure 4 Generic Structure for Permutation Testing If the samples are IID, permuting the dataset is not expected to change the value of the test statistics significantly. In particular, the original dataset and permuted datasets are expected to be drawn from the same distribution; therefore, their test statistics should be similar. Unusually high or low test statistics are expected to occur infrequently. However, if the samples are not IID, then the original and permuted test statistics may be significantly different. The counters Ci,0 and C i,1 are used to find the ranking of the original test statistics among the permuted test statistics (i.e., where a statistic for the original dataset fits within an ordered list of the permuted datasets). Extreme values for the counters suggest that the da

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.1 Permutation Testing. It supports [[SP800-90B_5.1_Permutation_Testing|5.1 Permutation Testing]].

## Relations
- Parent: [[SP800-90B_5.1_Permutation_Testing|5.1 Permutation Testing]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.1_Permutation_Testing|5.1 Permutation Testing]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.1_Permutation_Testing|5.1 Permutation Testing]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.1_Permutation_Testing|5.1 Permutation Testing]]

## Incoming edges
- [[SP800-90B_5.1_Permutation_Testing|5.1 Permutation Testing]] -> `evidenced_by`
- [[SP800-90B_5.1_Permutation_Testing|5.1 Permutation Testing]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
