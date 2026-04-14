---
id: concept-continuous-test
title: Continuous Test
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 12
page_end: 12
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

# Continuous Test

## Definition
32. In the context of the CCN-NPTRNG functionality class, these health tests shall be executed continuously on all digitized samples obtained from the noise source (i.e., raw random numbers) while the noise source is operating. 33. Continuous tests focus on the noise source behavior and aim to detect failures as the noise source produces output.

## Role in Source Document
This concept is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p012_continuous_test_001]]

## Evidence
- Pages 12 to 12: 32. In the context of the CCN-NPTRNG functionality class, these health tests shall be executed continuously on all digitized samples obtained from the noise source (i.e., raw random numbers) while the noise source is operating. 33. Continuous tests focus on the noise source behavior and aim to detect failures as the noise source produces output.
- Evidence notes: [[EV_p012_continuous_test_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p012_continuous_test_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p012_continuous_test_001]] -> `references`
- [[Health_Tests|Health Tests]] -> `related_to`
