---
id: evidence-procedure-reseeding-procedure
title: EV_p020_reseeding_procedure_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 20
page_end: 21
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
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - Reseeding Procedure
---

# EV_p020_reseeding_procedure_001

## Evidence text
107. Refreshing the internal state of a DRNG with sufficient entropy to allow recovery from a possible compromise. 108. After reseeding, even if an attacker knew the seed material, it shall not significantly be easier to determine the new internal state than the previous one. Usually, it would be a little easier to determine the new internal state, e.g., because the seed material and the old internal state are hashed.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY. It supports [[Reseeding_Procedure|Reseeding Procedure]].

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Reseeding_Procedure|Reseeding Procedure]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Reseeding_Procedure|Reseeding Procedure]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Reseeding_Procedure|Reseeding Procedure]]

## Incoming edges
- [[Reseeding_Procedure|Reseeding Procedure]] -> `evidenced_by`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
