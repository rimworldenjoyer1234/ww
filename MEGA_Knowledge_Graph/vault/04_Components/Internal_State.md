---
id: component-internal-state
title: Internal State
type: component
source_document: MEGA
source_file: mega.pdf
page_start: 17
page_end: 17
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
  - component
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Internal State

## Definition
79. In the context of the CCN-DRNG functionality class, internal state refers to the collection of all secret and non-secret digitized information of a DRNG as stored in memory at a given point in time.

## Role in Source Document
This component is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p017_internal_state_001]]

## Evidence
- Pages 17 to 17: 79. In the context of the CCN-DRNG functionality class, internal state refers to the collection of all secret and non-secret digitized information of a DRNG as stored in memory at a given point in time.
- Evidence notes: [[EV_p017_internal_state_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p017_internal_state_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[Entropy_Pool|Entropy Pool]] -> `may_coincide_with`
- [[Effective_Internal_State|Effective Internal State]] -> `part_of`
- [[EV_p017_internal_state_001]] -> `references`
