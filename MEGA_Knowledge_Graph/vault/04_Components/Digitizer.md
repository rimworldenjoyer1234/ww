---
id: component-digitizer
title: Digitizer
type: component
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
  - component
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Digitizer

## Definition
34. The component of the noise source responsible for transforming the raw random signal into raw random numbers. In other words, it is the part of the noise source that performs the digitization process on the raw random signal to produce the raw random numbers. 35. Note 11 [Digitization Function] provides a formal mathematical description of the digitalization process through a digitalization function.

## Role in Source Document
This component is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: [[Raw_Random_Numbers|Raw Random Numbers]], [[Raw_Random_Signal|Raw Random Signal]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p012_digitizer_001]]

## Evidence
- Pages 12 to 12: 34. The component of the noise source responsible for transforming the raw random signal into raw random numbers. In other words, it is the part of the noise source that performs the digitization process on the raw random signal to produce the raw random numbers. 35. Note 11 [Digitization Function] provides a formal mathematical description of the digitalization process through a digitalization function.
- Evidence notes: [[EV_p012_digitizer_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p012_digitizer_001]]
- `outputs` -> [[Raw_Random_Numbers|Raw Random Numbers]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `uses` -> [[Raw_Random_Signal|Raw Random Signal]]

## Incoming edges
- [[Digital_Stochastic_Model|Digital Stochastic Model]] -> `based_on`
- [[Noise_Source|Noise Source]] -> `composed_of`
- [[CCN-PTRNG]] -> `has_component`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p012_digitizer_001]] -> `references`
