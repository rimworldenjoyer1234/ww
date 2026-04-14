---
id: evidence-sp90b-section-4-2-types-of-health-tests
title: EV_sp80090b_p030_4_2_types_of_health_tests_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 30
page_end: 31
section_refs:
  - 4.2 Types of Health Tests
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
  - 4.2 Types of Health Tests
---

# EV_sp80090b_p030_4_2_types_of_health_tests_001

## Evidence text
4.2 Types of Health Tests

Health tests are applied to the outputs of a noise source before any conditioning is done. (It is permissible to also apply some health tests to conditioned outputs, but this is not required.)

Start-up health tests are designed to be performed after powering up, or rebooting, and before the first use of the entropy source. They provide some assurance that the entropy source components are working as expected before they are used during normal operating conditions, and that nothing has failed since the last time that the start-up tests were run. 6 The samples drawn from the noise source during the startup tests shall not be available for normal operations until the tests are completed; these samples may be discarded at any time, or may be used after the completion of the tests if there are no errors.

5 The submitter may claim a low entropy estimate (as described in Section 3.1.3) to reduce the false positive rates.

6 The specific conditions in which the startup tests must be run for FIPS-validated cryptographic modules are determined by the

requirements of FIPS 140. This document imposes no additional requirements for the use of start-up health testing. Continuous health tests are run indefinitely on the outputs of the noise source 7 while the noise source is operating. Continuous tests focus on the noise source behavior and aim to detect failures as the noise source produces outputs. The purpose of continuous tests is to allow the entropy source to detect many kinds of failures in its underlying noise source. These tests are run continuously on all digitized samples obtained from the noise source, and so tests must have a very low probability of raising a false alarm during the normal operation of the noise source. In many systems, a reasonable false positive probability will make it extremely unlikely that a properly functioning device will indicate a malfunction, even in a very long service life. Continuous tests are resource- constr

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 4.2 Types of Health Tests. It supports [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]].

## Relations
- Parent: [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]]

## Incoming edges
- [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]] -> `evidenced_by`
- [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
