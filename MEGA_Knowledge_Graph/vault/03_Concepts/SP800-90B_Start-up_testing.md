---
id: sp90b-concept-start-up-testing
title: Start-up testing
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 73
page_end: 73
section_refs:
  - Glossary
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

# Start-up testing

## Definition
A suite of health tests that are performed every time the entropy source is initialized or powered up. These tests are carried out on the noise source before any output is released from the entropy source.

## Role in Source Document
This concept is grounded in SP 800-90B and traced to Glossary.

## Relations
- Parent: [[SP800-90B_Glossary|Glossary]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]], [[SP800-90B_2.2.3_Health_Tests|2.2.3 Health Tests]], [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]], [[SP800-90B_Health_Tests|Health Tests]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p073_start_up_testing_001]]

## Evidence
- Pages 73 to 73: A suite of health tests that are performed every time the entropy source is initialized or powered up. These tests are carried out on the noise source before any output is released from the entropy source.
- Evidence notes: [[EV_sp80090b_p073_start_up_testing_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_2.2.3_Health_Tests|2.2.3 Health Tests]]
- `described_in` -> [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]]
- `evidenced_by` -> [[EV_sp80090b_p073_start_up_testing_001]]
- `part_of` -> [[SP800-90B_Glossary|Glossary]]

## Incoming edges
- [[SP800-90B_Glossary|Glossary]] -> `has_glossary_term`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_glossary_term`
- [[SP800-90B_2.2.3_Health_Tests|2.2.3 Health Tests]] -> `includes`
- [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]] -> `includes`
- [[SP800-90B_Health_Tests|Health Tests]] -> `includes`
- [[Start-Up_Test|Start-Up Test]] -> `maps_to`
- [[EV_sp80090b_p073_start_up_testing_001]] -> `references`
