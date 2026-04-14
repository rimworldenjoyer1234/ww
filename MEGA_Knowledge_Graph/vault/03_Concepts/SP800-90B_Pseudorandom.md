---
id: sp90b-concept-pseudorandom
title: Pseudorandom
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 9
page_end: 9
section_refs:
  - Glossary
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Pseudorandom

## Definition
A deterministic process (or data produced by such a process) whose output values are effectively indistinguishable from those of a random process as long as the internal states and internal actions of the process are unknown. For cryptographic purposes, “effectively indistinguishable” means “not within the computational limits established by the intended security strength.”

## Role in Source Document
This concept is grounded in SP 800-90B and traced to Glossary.

## Relations
- Parent: [[SP800-90B_Glossary|Glossary]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p009_pseudorandom_001]]

## Evidence
- Pages 9 to 9: A deterministic process (or data produced by such a process) whose output values are effectively indistinguishable from those of a random process as long as the internal states and internal actions of the process are unknown. For cryptographic purposes, “effectively indistinguishable” means “not within the computational limits established by the intended security strength.”
- Evidence notes: [[EV_sp80090b_p009_pseudorandom_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_sp80090b_p009_pseudorandom_001]]
- `part_of` -> [[SP800-90B_Glossary|Glossary]]

## Incoming edges
- [[SP800-90B_Glossary|Glossary]] -> `has_glossary_term`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_glossary_term`
- [[EV_sp80090b_p009_pseudorandom_001]] -> `references`
