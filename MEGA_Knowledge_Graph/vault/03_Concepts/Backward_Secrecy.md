---
id: property-backward-secrecy
title: Backward Secrecy
type: property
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
  - property
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Backward Secrecy

## Definition
22. In the context of the DRNG functionality classes, backward secrecy ensures that knowledge about previous output values cannot be derived with practical computational effort from the knowledge of current or subsequent output values. Together with the forward secrecy property, this ensures that a DRNG remains unpredictable. 23. "Deriving knowledge” means gaining significant advantage over blind guessing.

## Role in Source Document
This property is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: [[Backtracking_Resistance|Backtracking Resistance]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p011_backward_secrecy_001]]

## Evidence
- Pages 11 to 11: 22. In the context of the DRNG functionality classes, backward secrecy ensures that knowledge about previous output values cannot be derived with practical computational effort from the knowledge of current or subsequent output values. Together with the forward secrecy property, this ensures that a DRNG remains unpredictable. 23. "Deriving knowledge” means gaining significant advantage over blind guessing.
- Evidence notes: [[EV_p011_backward_secrecy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p011_backward_secrecy_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `related_to` -> [[Backtracking_Resistance|Backtracking Resistance]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[CCN-DRNG]] -> `has_property`
- [[EV_p011_backward_secrecy_001]] -> `references`
