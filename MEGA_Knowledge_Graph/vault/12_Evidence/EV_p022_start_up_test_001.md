---
id: evidence-concept-start-up-test
title: EV_p022_start_up_test_001
type: evidence_chunk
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
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - Start-Up Test
---

# EV_p022_start_up_test_001

## Evidence text
124. A test executed immediately after powering up or resetting the PTRNG, before any internal random number is output. Its goal is to detect catastrophic failures or severe statistical weaknesses in the entropy source prior to normal operation. 125. The Start-Up Test ensures that the noise source and associated components are functioning correctly and that no faults have occurred during initialization. It is typically implemented by adapting the Online Test and the Total Failure Test to the Start-Up context, applying adjusted evaluation criteria appropriate for the transient conditions.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY. It supports [[Start-Up_Test|Start-Up Test]].

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Start-Up_Test|Start-Up Test]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Start-Up_Test|Start-Up Test]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Start-Up_Test|Start-Up Test]]

## Incoming edges
- [[Start-Up_Test|Start-Up Test]] -> `evidenced_by`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
