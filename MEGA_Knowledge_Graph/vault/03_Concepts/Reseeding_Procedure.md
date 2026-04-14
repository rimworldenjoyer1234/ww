---
id: procedure-reseeding-procedure
title: Reseeding Procedure
type: procedure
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
  - procedure
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Reseeding Procedure

## Definition
107. Refreshing the internal state of a DRNG with sufficient entropy to allow recovery from a possible compromise. 108. After reseeding, even if an attacker knew the seed material, it shall not significantly be easier to determine the new internal state than the previous one. Usually, it would be a little easier to determine the new internal state, e.g., because the seed material and the old internal state are hashed.

## Role in Source Document
This procedure is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p020_reseeding_procedure_001]]

## Evidence
- Pages 20 to 21: 107. Refreshing the internal state of a DRNG with sufficient entropy to allow recovery from a possible compromise. 108. After reseeding, even if an attacker knew the seed material, it shall not significantly be easier to determine the new internal state than the previous one. Usually, it would be a little easier to determine the new internal state, e.g., because the seed material and the old internal state are hashed.
- Evidence notes: [[EV_p020_reseeding_procedure_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p020_reseeding_procedure_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[CCN-DRNG]] -> `has_procedure`
- [[EV_p020_reseeding_procedure_001]] -> `references`
