---
id: evidence-sp90b-section-4-4-approved-continuous-health-tests
title: EV_sp80090b_p033_4_4_approved_continuous_health_tests_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 33
page_end: 35
section_refs:
  - 4.4 Approved Continuous Health Tests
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
  - 4.4 Approved Continuous Health Tests
---

# EV_sp80090b_p033_4_4_approved_continuous_health_tests_001

## Evidence text
4.4 Approved Continuous Health Tests

This recommendation provides two approved health tests: the Repetition Count test, and the Adaptive Proportion test. If these two health tests are included among the continuous health tests of the entropy source, no other tests are required. However, the developer is advised to include additional continuous health tests tailored to the noise source. Both tests are designed to require minimal resources, and to be computed on-the-fly while noise source samples are being produced, possibly conditioned, and output by the entropy source. Neither test needs to delay the availability of the noise source samples. Like all statistical tests, both of these tests have a false positive probability – the probability that a correctly functioning noise source will fail the test on a given output. In many applications, a reasonable choice for the probability of type I error is α = 2−20; this value will be used in all the calculations in the rest of this section. The developer of the entropy source shall determine a reasonable probability of type I error (and corresponding cutoff values), based the details of the entropy source and its consuming application. 4.4.1 Repetition Count Test

The goal of the Repetition Count Test is to quickly detect catastrophic failures that cause the noise source to become "stuck" on a single output value for a long period of time. It can be considered as an update of the "stuck test" that was previously required for random number generators within FIPS-approved cryptographic modules. Note that this test is intended to detect a total failure of the noise source. Given the assessed min-entropy H of a noise source, the probability 9 of that source generating n identical samples consecutively is at most 2−H(n-1). The test declares an error if a sample is repeated C or more times. The cutoff value C is determined by the acceptable false-positive probability α and the entropy estimate H using the following formula

9 Th

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 4.4 Approved Continuous Health Tests. It supports [[SP800-90B_4.4_Approved_Continuous_Health_Tests|4.4 Approved Continuous Health Tests]].

## Relations
- Parent: [[SP800-90B_4.4_Approved_Continuous_Health_Tests|4.4 Approved Continuous Health Tests]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_4.4_Approved_Continuous_Health_Tests|4.4 Approved Continuous Health Tests]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_4.4_Approved_Continuous_Health_Tests|4.4 Approved Continuous Health Tests]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_4.4_Approved_Continuous_Health_Tests|4.4 Approved Continuous Health Tests]]

## Incoming edges
- [[SP800-90B_4.4_Approved_Continuous_Health_Tests|4.4 Approved Continuous Health Tests]] -> `evidenced_by`
- [[SP800-90B_4.4_Approved_Continuous_Health_Tests|4.4 Approved Continuous Health Tests]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
