---
id: evidence-sp90b-section-3-1-4-restart-tests
title: EV_sp80090b_p020_3_1_4_restart_tests_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 20
page_end: 22
section_refs:
  - 3.1.4 Restart Tests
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
  - 3.1.4 Restart Tests
---

# EV_sp80090b_p020_3_1_4_restart_tests_001

## Evidence text
3.1.4 Restart Tests

The entropy estimate of a noise source, calculated from a single, long-output sequence, might provide an overestimate if the noise source generates correlated sequences after restarts. Hence, an attacker with access to multiple noise source output sequences after restarts may be able to predict the next output sequence with much better success than the entropy estimate suggests.

The process of restarting a noise source may be different for different noise sources (e.g., powering off, cooling off, delaying ten seconds before extracting output from the noise source, etc.). The submitter shall define the restart process suitable for the submission. This process shall simulate the restart process expected in real-world use (e.g., the outputs are not generated until after the start-up tests are complete; see Section 4.2). All restarts are expected to be done in normal operating conditions.

The restart tests described in this section re-evaluate the entropy estimate for the noise source using different outputs from many restarts of the noise source. These tests are designed to ensure that:

- The noise source outputs generated after a restart are drawn from the same distribution as every other output.

- The distribution of samples in a restart sequence is independent of its position in the restart sequence. - The knowledge of other restart sequences does not offer additional advantage in predicting the next restart sequence.

3.1.4.1 Constructing Restart Data

To construct restart data, the entropy source shall be restarted r = 1000 times; for each restart, c = 1000 consecutive samples shall be collected directly from the noise source. The collection of the data shall be done as soon as the entropy source is ready to produce outputs for real-world use (e.g., after start-up tests). Note that an entropy source, in its real-world use and during restart testing, may inhibit outputs for a time immediately after restarting in order to allow any transient

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1.4 Restart Tests. It supports [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]].

## Relations
- Parent: [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]]

## Incoming edges
- [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]] -> `evidenced_by`
- [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
