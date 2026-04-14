---
id: evidence-sp90b-section-4-1-health-test-overview
title: EV_sp80090b_p030_4_1_health_test_overview_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 30
page_end: 30
section_refs:
  - 4.1 Health Test Overview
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
  - 4.1 Health Test Overview
---

# EV_sp80090b_p030_4_1_health_test_overview_001

## Evidence text
4.1 Health Test Overview

The health testing of a noise source is likely to be very technology-specific. Since, in most cases, the noise source will not produce unbiased, independent binary data, traditional statistical procedures (e.g., the randomness tests described in NIST SP 800-22) that test the hypothesis of unbiased, independent bits will almost always fail, and thus are not useful for monitoring the noise source. In general, tests on the noise source need to be tailored carefully, taking into account the expected statistical behavior of the correctly operating noise source.

The health testing of noise sources will typically be designed to detect failures of the noise source, based on the expected output during a failure, or to detect a deviation from the expected output during the correct operation of the noise source. Health tests are expected to raise an alarm in three cases: 1. When there is a significant decrease in the entropy of the outputs, 2. When noise source failures occur, or 3. When hardware fails, and implementations do not work correctly.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 4.1 Health Test Overview. It supports [[SP800-90B_4.1_Health_Test_Overview|4.1 Health Test Overview]].

## Relations
- Parent: [[SP800-90B_4.1_Health_Test_Overview|4.1 Health Test Overview]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_4.1_Health_Test_Overview|4.1 Health Test Overview]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_4.1_Health_Test_Overview|4.1 Health Test Overview]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_4.1_Health_Test_Overview|4.1 Health Test Overview]]

## Incoming edges
- [[SP800-90B_4.1_Health_Test_Overview|4.1 Health Test Overview]] -> `evidenced_by`
- [[SP800-90B_4.1_Health_Test_Overview|4.1 Health Test Overview]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
