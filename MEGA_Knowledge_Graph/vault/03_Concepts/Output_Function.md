---
id: function-output-function
title: Output Function
type: function
source_document: MEGA
source_file: mega.pdf
page_start: 19
page_end: 19
section_refs:
  - 1 INTRODUCTION
  - 1.4 GLOSSARY
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - "Output Function, 𝝍𝝍"
tags:
  - mega
  - function
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Output Function

## Definition
97. In the context of CCN-DRNGs functionality class, it refers to a function that generates internal random numbers from the current internal state in response to a request.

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
- Evidence: [[EV_p019_output_function_001]]

## Evidence
- Pages 19 to 19: 97. In the context of CCN-DRNGs functionality class, it refers to a function that generates internal random numbers from the current internal state in response to a request.
- Evidence notes: [[EV_p019_output_function_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p019_output_function_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `related_to` -> [[Generate_Function|Generate Function]]

## Incoming edges
- [[CCN-DRNG]] -> `has_function`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p019_output_function_001]] -> `references`
