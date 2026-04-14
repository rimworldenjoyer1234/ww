---
id: function-state-transition-function
title: State Transition Function
type: function
source_document: MEGA
source_file: mega.pdf
page_start: 22
page_end: 22
section_refs:
  - 1 INTRODUCTION
  - 1.4 GLOSSARY
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - "State Transition Function, 𝝓𝝓"
tags:
  - mega
  - function
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# State Transition Function

## Definition
126. A function that updates the internal state during the life cycle of the DRNG.

## Role in Source Document
This function is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: [[Generate_Function|Generate Function]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p022_state_transition_function_001]]

## Evidence
- Pages 22 to 22: 126. A function that updates the internal state during the life cycle of the DRNG.
- Evidence notes: [[EV_p022_state_transition_function_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p022_state_transition_function_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `related_to` -> [[Generate_Function|Generate Function]]

## Incoming edges
- [[CCN-DRNG]] -> `has_function`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p022_state_transition_function_001]] -> `references`
