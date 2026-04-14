---
id: component-mixing-function
title: Mixing Function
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

# Mixing Function

## Definition
85. This function takes raw random numbers as input and updates the entropy pool when it is required. If the entropy pool coincides with the internal state, the mixing function is functionally equivalent to the seed and reseed procedures of the DRNG. This term is specific to the CCN-NPTRNG functionality class.

## Role in Source Document
This component is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: [[Entropy_Pool|Entropy Pool]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p017_mixing_function_001]]

## Evidence
- Pages 17 to 17: 85. This function takes raw random numbers as input and updates the entropy pool when it is required. If the entropy pool coincides with the internal state, the mixing function is functionally equivalent to the seed and reseed procedures of the DRNG. This term is specific to the CCN-NPTRNG functionality class.
- Evidence notes: [[EV_p017_mixing_function_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p017_mixing_function_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `updates` -> [[Entropy_Pool|Entropy Pool]]

## Incoming edges
- [[CCN-NPTRNG]] -> `has_component`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p017_mixing_function_001]] -> `references`
