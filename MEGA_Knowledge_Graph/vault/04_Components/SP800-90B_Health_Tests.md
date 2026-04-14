---
id: sp90b-component-health-tests
title: Health Tests
type: component
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 10
page_end: 10
section_refs:
  - 2.2.3 Health Tests
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - component
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Health Tests

## Definition
2.2.3 Health Tests

Health tests are an integral part of the entropy source design that are intended to ensure that the noise source and the entire entropy source continue to operate as expected. When testing the entropy source, the end goal is to obtain assurance that failures of the entropy source are caught quickly and with a high probability. Another aspect of health testing strategy is determining the likely failure modes for the entropy source and, in particular, for the noise source. Health tests are expected to include tests that can detect these failure conditions.

The health tests can be separated into three categories: start-up tests, continuous tests (primarily on the noise source), and on-demand tests (See Section 4 for more information).

## Role in Source Document
This component is grounded in SP 800-90B and traced to 2.2.3 Health Tests.

## Relations
- Parent: None recorded.
- Children: [[SP800-90B_Continuous_test|Continuous test]], [[SP800-90B_On-demand_test|On-demand test]], [[SP800-90B_Start-up_testing|Start-up testing]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p010_health_tests_001]]

## Evidence
- Pages 10 to 10: 2.2.3 Health Tests Health tests are an integral part of the entropy source design that are intended to ensure that the noise source and the entire entropy source continue to operate as expected. When testing the entropy source, the end goal is to obtain assurance that failures of the entropy source are caught quickly and with a high probability. Another aspect of health testing strategy is determining the likely failure modes for the entropy source and, in particular, for the noise source. Health tests are expected to include tests that can detect these failure conditions. The health tests...
- Evidence notes: [[EV_sp80090b_p010_health_tests_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_2.2.3_Health_Tests|2.2.3 Health Tests]]
- `evidenced_by` -> [[EV_sp80090b_p010_health_tests_001]]
- `includes` -> [[SP800-90B_Continuous_test|Continuous test]]
- `includes` -> [[SP800-90B_On-demand_test|On-demand test]]
- `includes` -> [[SP800-90B_Start-up_testing|Start-up testing]]

## Incoming edges
- [[SP800-90B_Entropy_source|Entropy source]] -> `composed_of`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `defines`
- [[SP800-90B_2.2.3_Health_Tests|2.2.3 Health Tests]] -> `has_component`
- [[Health_Testing|Health Testing]] -> `is_distinct_from`
- [[Health_Tests|Health Tests]] -> `maps_to`
- [[EV_sp80090b_p010_health_tests_001]] -> `references`
- [[SP800-90B_Figure_1_Entropy_Source_Model|Figure 1. Entropy Source Model]] -> `summarizes`
- [[SP800-90B_HealthTest|HealthTest]] -> `uses`
