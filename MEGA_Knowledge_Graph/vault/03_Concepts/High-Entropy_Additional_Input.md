---
id: concept-high-entropy-additional-input
title: High-Entropy Additional Input
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 16
page_end: 16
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

# High-Entropy Additional Input

## Definition
67. In the context of the CCN-EDRNG functionality class, the wording “high-entropy additional input” is used if the additional input ensures enhanced forward secrecy. This requires that the additional input has at least 240 bits of min- entropy. 68. One-time high-entropy input cannot be compensated by many low-entropy additional inputs within several requests.

## Role in Source Document
This concept is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: [[CCN-EDRNG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p016_high_entropy_additional_input_001]]

## Evidence
- Pages 16 to 16: 67. In the context of the CCN-EDRNG functionality class, the wording “high-entropy additional input” is used if the additional input ensures enhanced forward secrecy. This requires that the additional input has at least 240 bits of min- entropy. 68. One-time high-entropy input cannot be compensated by many low-entropy additional inputs within several requests.
- Evidence notes: [[EV_p016_high_entropy_additional_input_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p016_high_entropy_additional_input_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `related_to` -> [[CCN-EDRNG]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p016_high_entropy_additional_input_001]] -> `references`
- [[Intermediate_Random_Numbers|Intermediate Random Numbers]] -> `related_to`
