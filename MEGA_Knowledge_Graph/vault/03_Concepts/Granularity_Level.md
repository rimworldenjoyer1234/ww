---
id: concept-granularity-level
title: Granularity Level
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 15
page_end: 15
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

# Granularity Level

## Definition
62. An auxiliary term to express for which segments of the output of a DRNG security properties such as forward secrecy, backward secrecy, and enhanced backward secrecy hold. 63. The DRNG provides an algorithmic property (forward secrecy, backward secrecy or enhanced backward secrecy) on the: - Granularity level of internal random numbers (or within requests): if knowledge about subsequent internal random numbers cannot be derived with practical computational effort from the knowledge of current or previous internal random numbers. - Granularity level of requests: if knowledge about previous requests cannot be derived with a practical computational effort from the knowledge of the current internal state of a DRNG.

## Role in Source Document
This concept is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p015_granularity_level_001]]

## Evidence
- Pages 15 to 15: 62. An auxiliary term to express for which segments of the output of a DRNG security properties such as forward secrecy, backward secrecy, and enhanced backward secrecy hold. 63. The DRNG provides an algorithmic property (forward secrecy, backward secrecy or enhanced backward secrecy) on the: - Granularity level of internal random numbers (or within requests): if knowledge about subsequent internal random numbers cannot be derived with practical computational effort from the knowledge of current or previous internal random numbers. - Granularity level of requests: if knowledge about previou...
- Evidence notes: [[EV_p015_granularity_level_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p015_granularity_level_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p015_granularity_level_001]] -> `references`
