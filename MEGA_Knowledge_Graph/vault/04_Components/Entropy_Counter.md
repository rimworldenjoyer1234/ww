---
id: component-entropy-counter
title: Entropy Counter
type: component
source_document: MEGA
source_file: mega.pdf
page_start: 13
page_end: 14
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

# Entropy Counter

## Definition
47. In the context of the CCN-NPTRNG functionality class, the entropy counter is an entropy pool component responsible for tracking the amount of entropy that has been introduced into the entropy pool, as well as the amount that has been extracted. The extracted amount corresponds to the number of internal random number bits that have been output. 48. The entropy counter is capped by both the maximum amount of entropy that the mixing function can insert into the entropy pool and the maximum amount of entropy that the entropy pool can store. 49. The NPTRNG shall never generate more internal random number bits than indicated by the entropy counter.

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
- Evidence: [[EV_p013_entropy_counter_001]]

## Evidence
- Pages 13 to 14: 47. In the context of the CCN-NPTRNG functionality class, the entropy counter is an entropy pool component responsible for tracking the amount of entropy that has been introduced into the entropy pool, as well as the amount that has been extracted. The extracted amount corresponds to the number of internal random number bits that have been output. 48. The entropy counter is capped by both the maximum amount of entropy that the mixing function can insert into the entropy pool and the maximum amount of entropy that the entropy pool can store. 49. The NPTRNG shall never generate more internal...
- Evidence notes: [[EV_p013_entropy_counter_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p013_entropy_counter_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `tracks` -> [[Entropy_Pool|Entropy Pool]]

## Incoming edges
- [[CCN-NPTRNG]] -> `has_component`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p013_entropy_counter_001]] -> `references`
