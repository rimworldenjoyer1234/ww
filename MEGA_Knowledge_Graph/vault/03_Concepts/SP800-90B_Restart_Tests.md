---
id: sp90b-procedure-restart-tests
title: Restart Tests
type: procedure
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 18
page_end: 18
section_refs:
  - 3.1.4 Restart Tests
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - procedure
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Restart Tests

## Definition
3.1.4 Restart Tests

The entropy estimate of a noise source, calculated from a single, long-output sequence, might provide an overestimate if the noise source generates correlated sequences after restarts. Hence, an attacker with access to multiple noise source output sequences after restarts may be able to predict the next output sequence with much better success than the entropy estimate suggests.

The process of restarting a noise source may be different for different noise sources (e.g., powering off, cooling off, delaying ten seconds before extracting output from the noise source, etc.). The submitter shall define the restart process suitable for the submission. This process shall simulate the restart process expected in real-world use (e.g., the outputs are not generated until after the start-up tests are complete; see Section 4.2). All restarts are expected to be done in normal operating conditions.

The restart tests described in this section re-evaluate the entropy estimate for the noise source using different outputs from many restarts of the noise source. These tests are designed to ensure that:

- The noise source outputs generated after a restart are drawn from the same distribution as every other output.

- The distribution of samples in a restart sequence is independent of its position in the restart sequence. - The knowledge of other restart sequences does not offer additional advantage in predicting the next restart sequence.

3.1.4.1 Constructing Restart Data

To construct restart data, the entropy source shall be restarted r = 1000 times; for each restart, c = 1000 consecutive samples shall be collected directly from the noise source. The collection of the data shall be done as soon as the entropy source is ready to produce outputs for real-world use (e.g., after start-up tests). Note that an entropy source, in its real-world use and during restart testing, may inhibit outputs for a time immediately after restarting in order to allow any transient weak behavior to pass. The output samples are stored in an r by c matrix M, where M[i][j] represents the jth sample from the ith restart.

Two datasets are constructed using the matrix M:

- The row dataset is constructed by concatenating the rows of the matrix M, i.e., the row dataset is M[1][1] ||…|| M[1][c] || M[2][1] ||…|| M[2][c] || … || M[r][1] ||…|| M[r][c]. - The column dataset is constructed by concatenating the columns of the matrix M, i.e., the column dataset is M[1][1] ||…|| M[r][1] || M[1][2] ||…|| M[r][2] || …|| M[1][c] ||…|| M[r][c].

3.1.4.2 Validation Testing

The restart tests check the relations between noise source samples generated after restarting the entropy source, and compare the results to the initial entropy estimate, HI (see Section 3.1.3).

First, the sanity check described in Section 3.1.4.3 is performed on the matrix M. If the test fails, the validation fails and no entropy estimate is awarded. If the noise source does not fail the sanity check, then the

## Role in Source Document
This procedure is grounded in SP 800-90B and traced to 3.1.4 Restart Tests.

## Relations
- Parent: [[SP800-90B_Validation_Process|Validation Process]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p018_restart_tests_001]]

## Evidence
- Pages 18 to 18: 3.1.4 Restart Tests The entropy estimate of a noise source, calculated from a single, long-output sequence, might provide an overestimate if the noise source generates correlated sequences after restarts. Hence, an attacker with access to multiple noise source output sequences after restarts may be able to predict the next output sequence with much better success than the entropy estimate suggests. The process of restarting a noise source may be different for different noise sources (e.g., powering off, cooling off, delaying ten seconds before extracting output from the noise source, etc.)....
- Evidence notes: [[EV_sp80090b_p018_restart_tests_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]]
- `evidenced_by` -> [[EV_sp80090b_p018_restart_tests_001]]

## Incoming edges
- [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]] -> `defines`
- [[SP800-90B_Validation_Process|Validation Process]] -> `includes`
- [[EV_sp80090b_p018_restart_tests_001]] -> `references`
- [[SP800-90B_Figure_2_Entropy_Estimation_Strategy|Figure 2. Entropy Estimation Strategy]] -> `summarizes`
