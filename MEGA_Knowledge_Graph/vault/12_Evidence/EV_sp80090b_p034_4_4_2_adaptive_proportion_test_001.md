---
id: evidence-sp90b-section-4-4-2-adaptive-proportion-test
title: EV_sp80090b_p034_4_4_2_adaptive_proportion_test_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 34
page_end: 35
section_refs:
  - 4.4.2 Adaptive Proportion Test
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
  - 4.4.2 Adaptive Proportion Test
---

# EV_sp80090b_p034_4_4_2_adaptive_proportion_test_001

## Evidence text
4.4.2 Adaptive Proportion Test

The Adaptive Proportion Test is designed to detect a large loss of entropy that might occur as a result of some physical failure or environmental change affecting the noise source. The test continuously measures the local frequency of occurrence of a sample value in a sequence of noise source samples to determine if the sample occurs too frequently. Thus, the test is able to detect when some value begins to occur much more frequently than expected, given the source's assessed entropy per sample. Note that this test is intended to detect more subtle failures of the noise source, rather than the kind of total failure detected by the Repetition Count Test. The test takes a sample from the noise source, and then counts the number of times that the same value occurs within the next W-1 samples. If that count reaches the cutoff value C, the test declares an error. The window size W is selected based on the alphabet size, and shall be assigned to 1024 if the noise source is binary (that is, the noise source produces only two distinct values) and 512 if the noise source is not binary (that is, the noise source produces more than two distinct values). Let next() yield the next sample from the noise source. Given a continuous sequence of noise samples, the cutoff value C and the window size W, the adaptive proportion test is performed as follows: 1. A= next() 2. B=1. 3. For i = 1 to W–1 If (A = next()) B=B+1 If (B ≥ C) signal a failure 4. Go to Step 1.

The cutoff value C is chosen such that the probability of observing C or more identical samples in

a window size of W is at most α. Mathematically, C satisfies the following equation 10: Pr (B ≥ C) ≤ α . For binary sources, the developer is allowed to extend the test by also checking that W-B ≥ C, which would guarantee that a binary value occurring too frequently will be caught on the first test window. For noise sources where the alphabet size is large (e.g., greater than 256), the submitter m

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 4.4.2 Adaptive Proportion Test. It supports [[SP800-90B_4.4.2_Adaptive_Proportion_Test|4.4.2 Adaptive Proportion Test]].

## Relations
- Parent: [[SP800-90B_4.4.2_Adaptive_Proportion_Test|4.4.2 Adaptive Proportion Test]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_4.4.2_Adaptive_Proportion_Test|4.4.2 Adaptive Proportion Test]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_4.4.2_Adaptive_Proportion_Test|4.4.2 Adaptive Proportion Test]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_4.4.2_Adaptive_Proportion_Test|4.4.2 Adaptive Proportion Test]]

## Incoming edges
- [[SP800-90B_4.4.2_Adaptive_Proportion_Test|4.4.2 Adaptive Proportion Test]] -> `evidenced_by`
- [[SP800-90B_4.4.2_Adaptive_Proportion_Test|4.4.2 Adaptive Proportion Test]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
