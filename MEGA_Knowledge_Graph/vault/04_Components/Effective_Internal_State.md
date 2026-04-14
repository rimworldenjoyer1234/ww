---
id: component-effective-internal-state
title: Effective Internal State
type: component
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
  - component
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Effective Internal State

## Definition
40. The security-critical part of the internal state of a DRNG that an attacker does not know and that he cannot determine or guess (with probability that is significantly greater than indicated by its size, assuming optimal encoding) from the knowledge of subsequences of internal random numbers. 41. This definition does not take an attacker with unlimited computational power into account, because such an attacker could determine the entire internal state by just knowing a few output numbers. Instead, this definition aims at computational security.

## Role in Source Document
This component is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[04_Components/Internal_State|Internal State]], [[MEGA]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p013_effective_internal_state_001]]

## Evidence
- Pages 13 to 13: 40. The security-critical part of the internal state of a DRNG that an attacker does not know and that he cannot determine or guess (with probability that is significantly greater than indicated by its size, assuming optimal encoding) from the knowledge of subsequences of internal random numbers. 41. This definition does not take an attacker with unlimited computational power into account, because such an attacker could determine the entire internal state by just knowing a few output numbers. Instead, this definition aims at computational security.
- Evidence notes: [[EV_p013_effective_internal_state_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p013_effective_internal_state_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `part_of` -> [[04_Components/Internal_State|Internal State]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p013_effective_internal_state_001]] -> `references`
