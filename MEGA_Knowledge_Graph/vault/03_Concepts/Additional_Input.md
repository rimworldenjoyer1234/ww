---
id: concept-additional-input
title: Additional Input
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

# Additional Input

## Definition
19. Any data that is input into a DRNG by the state transition function (i.e., not by the seeding procedure or reseeding procedures). This data can be provided by an internal or external entropy source (PTRNG, HPTRNG or NPTRNG); they can or may not contain entropy; they may be provided by a reliable source or be under the control of an attacker.

## Role in Source Document
This concept is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: [[09_Standards_and_References/SP_800-90A/Additional_Input|Additional Input]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p011_additional_input_001]]

## Evidence
- Pages 11 to 11: 19. Any data that is input into a DRNG by the state transition function (i.e., not by the seeding procedure or reseeding procedures). This data can be provided by an internal or external entropy source (PTRNG, HPTRNG or NPTRNG); they can or may not contain entropy; they may be provided by a reliable source or be under the control of an attacker.
- Evidence notes: [[EV_p011_additional_input_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p011_additional_input_001]]
- `maps_to` -> [[09_Standards_and_References/SP_800-90A/Additional_Input|Additional Input]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p011_additional_input_001]] -> `references`
