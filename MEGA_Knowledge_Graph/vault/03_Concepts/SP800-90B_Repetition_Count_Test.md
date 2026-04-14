---
id: sp90b-concept-repetition-count-test
title: Repetition Count Test
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 33
page_end: 33
section_refs:
  - 4.4.1 Repetition Count Test
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Repetition Count Test

## Definition
4.4.1 Repetition Count Test

The goal of the Repetition Count Test is to quickly detect catastrophic failures that cause the noise source to become "stuck" on a single output value for a long period of time. It can be considered as an update of the "stuck test" that was previously required for random number generators within FIPS-approved cryptographic modules. Note that this test is intended to detect a total failure of the noise source. Given the assessed min-entropy H of a noise source, the probability 9 of that source generating n identical samples consecutively is at most 2−H(n-1). The test declares an error if a sample is repeated C or more times. The cutoff value C is determined by the acceptable false-positive probability α and the entropy estimate H using the following formula

9 This probability can be obtained as follows. Let a random variable take possible values with probabilities p , for i=1,..,k, where i p1≥p2≥…≥pk . Then, the probability of producing any C identical consecutive samples is ∑ piC. Since, ∑ piC is less than or equal to p1. p1C−1+ p2.p1C−1+…+ pk.p1C−1= (p1+…+pk) p1C−1 = p1C-1 = 2−H(C−1).  − log 2 α  C = 1+   H  .

This value of C is the smallest integer satisfying the inequality α ≥2−H (C−1), which ensures that the probability of obtaining a sequence of identical values from C consecutive noise source samples is at most α. For example, for α = 2−20, an entropy source with H = 2.0 bits per sample would have a repetition count test cutoff value of 1+20/2.0 = 11. Let next() yield the next sample from the noise source. Given a continuous sequence of noise source samples, and the cutoff value C, the repetition count test is performed as follows: 1. A=next() 2. B =1

3. X=next() 4. If (X = A), B=B+1 If (B ≥ C), signal a failure. else: A=X B=1 5. Repeat Step 3.

This test's cutoff value can be applied to any entropy estimate, H, including very small and very large estimates. However, it is important to note that this test is not very powerful – it is able to detect only catastrophic failures of a noise source. For example, a noise source evaluated at eight bits of min-entropy per sample has a cutoff value of six repetitions to ensure a false-positive rate of approximately once per 1012 samples generated. If that noise source somehow failed to the point that each sample had a 1/16 probability of being the same as the previous sample, so that it was providing only four bits of min-entropy per sample, it would still be expected to take about one million samples before the repetition count test would notice the problem.

## Role in Source Document
This concept is grounded in SP 800-90B and traced to 4.4.1 Repetition Count Test.

## Relations
- Parent: [[SP800-90B_Continuous_test|Continuous test]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p033_repetition_count_test_001]]

## Evidence
- Pages 33 to 33: 4.4.1 Repetition Count Test The goal of the Repetition Count Test is to quickly detect catastrophic failures that cause the noise source to become "stuck" on a single output value for a long period of time. It can be considered as an update of the "stuck test" that was previously required for random number generators within FIPS-approved cryptographic modules. Note that this test is intended to detect a total failure of the noise source. Given the assessed min-entropy H of a noise source, the probability 9 of that source generating n identical samples consecutively is at most 2−H(n-1). The...
- Evidence notes: [[EV_sp80090b_p033_repetition_count_test_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_4.4.1_Repetition_Count_Test|4.4.1 Repetition Count Test]]
- `evidenced_by` -> [[EV_sp80090b_p033_repetition_count_test_001]]

## Incoming edges
- [[SP800-90B_4.4.1_Repetition_Count_Test|4.4.1 Repetition Count Test]] -> `defines`
- [[SP800-90B_Continuous_test|Continuous test]] -> `includes`
- [[EV_sp80090b_p033_repetition_count_test_001]] -> `references`
- [[Total_Failure_Test|Total Failure Test]] -> `related_to`
