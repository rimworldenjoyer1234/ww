---
id: concept-raw-random-signal
title: Raw Random Signal
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 20
page_end: 20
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

# Raw Random Signal

## Definition
102. The raw random signal is the output of the analog noise source. In other words, it represents the initial stage of the random numbers, prior to the digitization.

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
- Evidence: [[EV_p020_raw_random_signal_001]]

## Evidence
- Pages 20 to 20: 102. The raw random signal is the output of the analog noise source. In other words, it represents the initial stage of the random numbers, prior to the digitization.
- Evidence notes: [[EV_p020_raw_random_signal_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p020_raw_random_signal_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[Analog_Noise_Source|Analog Noise Source]] -> `outputs`
- [[EV_p020_raw_random_signal_001]] -> `references`
- [[Digitizer]] -> `uses`
