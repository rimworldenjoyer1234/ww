---
id: evidence-component-entropy-counter
title: EV_p013_entropy_counter_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 13
page_end: 14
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
  - Entropy Counter
---

# EV_p013_entropy_counter_001

## Evidence text
47. In the context of the CCN-NPTRNG functionality class, the entropy counter is an entropy pool component responsible for tracking the amount of entropy that has been introduced into the entropy pool, as well as the amount that has been extracted. The extracted amount corresponds to the number of internal random number bits that have been output. 48. The entropy counter is capped by both the maximum amount of entropy that the mixing function can insert into the entropy pool and the maximum amount of entropy that the entropy pool can store. 49. The NPTRNG shall never generate more internal random number bits than indicated by the entropy counter.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY. It supports [[Entropy_Counter|Entropy Counter]].

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Entropy_Counter|Entropy Counter]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Entropy_Counter|Entropy Counter]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Entropy_Counter|Entropy Counter]]

## Incoming edges
- [[Entropy_Counter|Entropy Counter]] -> `evidenced_by`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
