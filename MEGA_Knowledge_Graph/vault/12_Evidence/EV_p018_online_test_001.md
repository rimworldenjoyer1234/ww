---
id: evidence-concept-online-test
title: EV_p018_online_test_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 18
page_end: 18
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
  - Online Test
---

# EV_p018_online_test_001

## Evidence text
88. A statistical test applied to the raw random numbers (or to random data from earlier stages of the generation process) while the PTRNG is in operation. Its objective is to detect in a timely manner any unacceptable degradation of entropy, typically caused by changes in the noise source behavior or in the environmental conditions. Upon detecting such degradation, the system must raise an alarm and prevent the output of insufficiently random data. 89. Online Test is tailored to the specific stochastic model of the PTRNG and operates over fixed-size windows of consecutive random values. Due to the finite sample size, these tests are subject to statistical limitations, such as false positives (false alarms) and false negatives (silent failures). Therefore, the choice of window size and decision thresholds must balance prompt detection with statistical reliability. 90. The effectiveness of the Online Test is defined by its ability to distinguish between normal operation (model parameters within acceptable bounds) and degraded states (parameters outside of those bounds), and to do so early enough to avoid the use of low-entropy outputs in cryptographic functions.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY. It supports [[Online_Test|Online Test]].

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Online_Test|Online Test]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Online_Test|Online Test]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Online_Test|Online Test]]

## Incoming edges
- [[Online_Test|Online Test]] -> `evidenced_by`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
