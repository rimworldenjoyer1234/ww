---
id: concept-time-local-stationary
title: (Time-Local) Stationary
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 24
page_end: 24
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

# (Time-Local) Stationary

## Definition
130. A sequence of random variables is considered to be “time-local” stationarily distributed if this sequence may be viewed as stationarily distributed at least over “short” timescales (in absolute time) that are, however, “large” compared to periods needed to generate samples for the Online Test and the tester tests. 131. This is an AIS-31 specific term.

## Role in Source Document
This concept is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: [[Online_Test|Online Test]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p024_time_local_stationary_001]]

## Evidence
- Pages 24 to 24: 130. A sequence of random variables is considered to be “time-local” stationarily distributed if this sequence may be viewed as stationarily distributed at least over “short” timescales (in absolute time) that are, however, “large” compared to periods needed to generate samples for the Online Test and the tester tests. 131. This is an AIS-31 specific term.
- Evidence notes: [[EV_p024_time_local_stationary_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p024_time_local_stationary_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `related_to` -> [[Online_Test|Online Test]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p024_time_local_stationary_001]] -> `references`
- [[Failure_Mode_Analysis|Failure Mode Analysis]] -> `related_to`
