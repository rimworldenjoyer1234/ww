---
id: evidence-sp90b-section-4-3-requirements-for-health-tests
title: EV_sp80090b_p031_4_3_requirements_for_health_tests_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 31
page_end: 33
section_refs:
  - 4.3 Requirements for Health Tests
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
  - 4.3 Requirements for Health Tests
---

# EV_sp80090b_p031_4_3_requirements_for_health_tests_001

## Evidence text
4.3 Requirements for Health Tests

Health tests on the noise source are a required component of an entropy source. The health tests shall include both continuous and start-up tests. 1. The continuous tests shall include either: a. The approved continuous health tests, described in Section 4.4, or b. Some developer-defined tests that meet the requirements for a substitution of those approved tests, as described in Section 4.5. If developer-defined health tests are used in place of any of the approved health tests, the tester shall verify that the implemented tests detect the failure conditions detected by the approved continuous health tests, as described in Section 4.4. The need to use the two approved continuous health tests can be avoided by providing convincing evidence that the failure being considered will be reliably

7 Entropy sources may have a warm-up phase in which the outputs are inhibited for a time immediately after startup. Continuous

health testing is not required during the warm up phase. detected by the developer-defined continuous tests. This evidence may be a proof or the results of statistical simulations. c. The continuous tests may include additional tests defined by the developer. 2. When the health tests fail, the entropy source shall notify the consuming application (e.g., the RBG) of the error condition. The developer may have defined different types of failures (e.g., intermittent and persistent), and the application is allowed to react differently to different types of failures (e.g., by inhibiting output for a short time). The developer is allowed to define different cutoff values to detect intermittent and persistent failures. If so, these values (with corresponding false alarm probabilities) shall be specified in the submission documentation. If the entropy source detects intermittent failures and allows the noise source to return to normal functioning, the designer shall provide evidence that: a) The intermittent failures

handled in

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 4.3 Requirements for Health Tests. It supports [[SP800-90B_4.3_Requirements_for_Health_Tests|4.3 Requirements for Health Tests]].

## Relations
- Parent: [[SP800-90B_4.3_Requirements_for_Health_Tests|4.3 Requirements for Health Tests]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_4.3_Requirements_for_Health_Tests|4.3 Requirements for Health Tests]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_4.3_Requirements_for_Health_Tests|4.3 Requirements for Health Tests]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_4.3_Requirements_for_Health_Tests|4.3 Requirements for Health Tests]]

## Incoming edges
- [[SP800-90B_4.3_Requirements_for_Health_Tests|4.3 Requirements for Health Tests]] -> `evidenced_by`
- [[SP800-90B_4.3_Requirements_for_Health_Tests|4.3 Requirements for Health Tests]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
