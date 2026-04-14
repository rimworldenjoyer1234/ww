---
id: concept-compression-rate
title: Compression Rate
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 11
page_end: 11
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

# Compression Rate

## Definition
24. Ratio between the average input bit length of the cryptographic post-processing algorithm and the bit length of the resulting internal random numbers per (short) time interval; ideally holds for each internal random number. This term is specific to the CCN-HPTRNG functionality class. 25. To increase the entropy per bit, the compression rate must be > 1.

## Role in Source Document
This concept is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: [[CCN-HPTRNG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p011_compression_rate_001]]

## Evidence
- Pages 11 to 11: 24. Ratio between the average input bit length of the cryptographic post-processing algorithm and the bit length of the resulting internal random numbers per (short) time interval; ideally holds for each internal random number. This term is specific to the CCN-HPTRNG functionality class. 25. To increase the entropy per bit, the compression rate must be > 1.
- Evidence notes: [[EV_p011_compression_rate_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrains` -> [[CCN-HPTRNG]]
- `evidenced_by` -> [[EV_p011_compression_rate_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p011_compression_rate_001]] -> `references`
