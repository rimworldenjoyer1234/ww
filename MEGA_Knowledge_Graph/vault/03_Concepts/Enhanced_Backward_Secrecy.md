---
id: property-enhanced-backward-secrecy
title: Enhanced Backward Secrecy
type: property
source_document: MEGA
source_file: mega.pdf
page_start: 13
page_end: 13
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

# Enhanced Backward Secrecy

## Definition
42. In the context of the DRNG functionality classes, enhanced backward secrecy ensures that knowledge about previous output values cannot be derived with practical computational effort from the knowledge of the current internal state of the DRNG. A DRNG that offers enhanced backward secrecy is more secure than one that provides only backward secrecy and forward secrecy. These properties aim to lessen the impact of a compromise of the internal state. 43. “Deriving knowledge” means gaining significant advantage over blind guessing.

## Role in Source Document
This property is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p013_enhanced_backward_secrecy_001]]

## Evidence
- Pages 13 to 13: 42. In the context of the DRNG functionality classes, enhanced backward secrecy ensures that knowledge about previous output values cannot be derived with practical computational effort from the knowledge of the current internal state of the DRNG. A DRNG that offers enhanced backward secrecy is more secure than one that provides only backward secrecy and forward secrecy. These properties aim to lessen the impact of a compromise of the internal state. 43. “Deriving knowledge” means gaining significant advantage over blind guessing.
- Evidence notes: [[EV_p013_enhanced_backward_secrecy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p013_enhanced_backward_secrecy_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p013_enhanced_backward_secrecy_001]] -> `references`
- [[CCN-EDRNG]] -> `related_to`
