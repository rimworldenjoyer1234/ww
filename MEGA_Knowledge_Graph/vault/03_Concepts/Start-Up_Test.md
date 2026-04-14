---
id: concept-start-up-test
title: Start-Up Test
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 22
page_end: 22
section_refs:
  - 1 INTRODUCTION
  - 1.4 GLOSSARY
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Start-Up Test

## Definition
124. A test executed immediately after powering up or resetting the PTRNG, before any internal random number is output. Its goal is to detect catastrophic failures or severe statistical weaknesses in the entropy source prior to normal operation. 125. The Start-Up Test ensures that the noise source and associated components are functioning correctly and that no faults have occurred during initialization. It is typically implemented by adapting the Online Test and the Total Failure Test to the Start-Up context, applying adjusted evaluation criteria appropriate for the transient conditions.

## Role in Source Document
This concept is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]], [[Health_Tests|Health Tests]]
- Children: None recorded.
- Related concepts: [[Online_Test|Online Test]], [[SP800-90B_Start-up_testing|Start-up testing]], [[Total_Failure_Test|Total Failure Test]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p022_start_up_test_001]]

## Evidence
- Pages 22 to 22: 124. A test executed immediately after powering up or resetting the PTRNG, before any internal random number is output. Its goal is to detect catastrophic failures or severe statistical weaknesses in the entropy source prior to normal operation. 125. The Start-Up Test ensures that the noise source and associated components are functioning correctly and that no faults have occurred during initialization. It is typically implemented by adapting the Online Test and the Total Failure Test to the Start-Up context, applying adjusted evaluation criteria appropriate for the transient conditions.
- Evidence notes: [[EV_p022_start_up_test_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p022_start_up_test_001]]
- `maps_to` -> [[SP800-90B_Start-up_testing|Start-up testing]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `related_to` -> [[Online_Test|Online Test]]
- `related_to` -> [[Total_Failure_Test|Total Failure Test]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[Health_Tests|Health Tests]] -> `includes`
- [[EV_p022_start_up_test_001]] -> `references`
