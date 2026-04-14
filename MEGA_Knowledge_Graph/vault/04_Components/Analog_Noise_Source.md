---
id: component-analog-noise-source
title: Analog Noise Source
type: component
source_document: MEGA
source_file: mega.pdf
page_start: 11
page_end: 11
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

# Analog Noise Source

## Definition
20. In the context of the CCN-PTRNG functionality class, the component that harnesses the physical phenomenon which generates its inherent unpredictability. 21. This component shall not perform any digitization; its output is the raw random signal.

## Role in Source Document
This component is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: [[Raw_Random_Signal|Raw Random Signal]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p011_analog_noise_source_001]]

## Evidence
- Pages 11 to 11: 20. In the context of the CCN-PTRNG functionality class, the component that harnesses the physical phenomenon which generates its inherent unpredictability. 21. This component shall not perform any digitization; its output is the raw random signal.
- Evidence notes: [[EV_p011_analog_noise_source_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p011_analog_noise_source_001]]
- `outputs` -> [[Raw_Random_Signal|Raw Random Signal]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[Analog_Stochastic_Model|Analog Stochastic Model]] -> `based_on`
- [[Noise_Source|Noise Source]] -> `composed_of`
- [[CCN-PTRNG]] -> `has_component`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p011_analog_noise_source_001]] -> `references`
- [[Internal_Random_Numbers|Internal Random Numbers]] -> `related_to`
- [[Noise_Source|Noise Source]] -> `related_to`
