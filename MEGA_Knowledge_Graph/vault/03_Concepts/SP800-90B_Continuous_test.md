---
id: sp90b-concept-continuous-test
title: Continuous test
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 14
page_end: 14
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

# Continuous test

## Definition
A type of health test performed within an entropy source on the output of its noise source in order to gain some level of assurance that the noise source is working correctly, prior to producing each output from the entropy source.

## Role in Source Document
This concept is grounded in SP 800-90B and traced to Glossary.

## Relations
- Parent: [[SP800-90B_Glossary|Glossary]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]], [[SP800-90B_2.2.3_Health_Tests|2.2.3 Health Tests]], [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]], [[SP800-90B_Health_Tests|Health Tests]]
- Children: [[SP800-90B_Adaptive_Proportion_Test|Adaptive Proportion Test]], [[SP800-90B_Repetition_Count_Test|Repetition Count Test]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p014_continuous_test_001]]

## Evidence
- Pages 14 to 14: A type of health test performed within an entropy source on the output of its noise source in order to gain some level of assurance that the noise source is working correctly, prior to producing each output from the entropy source.
- Evidence notes: [[EV_sp80090b_p014_continuous_test_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_2.2.3_Health_Tests|2.2.3 Health Tests]]
- `described_in` -> [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]]
- `evidenced_by` -> [[EV_sp80090b_p014_continuous_test_001]]
- `includes` -> [[SP800-90B_Adaptive_Proportion_Test|Adaptive Proportion Test]]
- `includes` -> [[SP800-90B_Repetition_Count_Test|Repetition Count Test]]
- `part_of` -> [[SP800-90B_Glossary|Glossary]]

## Incoming edges
- [[SP800-90B_Glossary|Glossary]] -> `has_glossary_term`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_glossary_term`
- [[SP800-90B_2.2.3_Health_Tests|2.2.3 Health Tests]] -> `includes`
- [[SP800-90B_4.2_Types_of_Health_Tests|4.2 Types of Health Tests]] -> `includes`
- [[SP800-90B_Health_Tests|Health Tests]] -> `includes`
- [[Online_Test|Online Test]] -> `partially_equivalent_to`
- [[EV_sp80090b_p014_continuous_test_001]] -> `references`
- [[SP800-90B_Table_2_Example_cutoff_values_of_the_Adaptive_Proportion_Test|Table 2. Example cutoff values of the Adaptive Proportion Test]] -> `summarizes`
