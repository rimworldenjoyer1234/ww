---
id: parameter_set-a-real
title: A_real
type: parameter_set
source_document: MEGA
source_file: mega.pdf
page_start: 22
page_end: 22
section_refs:
  - 1 INTRODUCTION
  - 1.4 GLOSSARY
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Set A_real
  - Set 𝑨𝑨𝒓𝒓𝒓𝒓𝒓𝒓𝒓𝒓
tags:
  - mega
  - parameter_set
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# A_real

## Definition
122. The subset of parameter values from the stochastic model that are expected to occur during normal operation of the PTRNG across the entire admissible range of environmental conditions. 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 represents the typical behavior of the TOE in practice and shall be a subset of 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 , ensuring that the entropy requirements are met across all expected real-world scenarios. 123. Note 25 [Real Parameters] provides a formal definition.

## Role in Source Document
This parameter set is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p022_a_real_001]]

## Evidence
- Pages 22 to 22: 122. The subset of parameter values from the stochastic model that are expected to occur during normal operation of the PTRNG across the entire admissible range of environmental conditions. 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 represents the typical behavior of the TOE in practice and shall be a subset of 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 , ensuring that the entropy requirements are met across all expected real-world scenarios. 123. Note 25 [Real Parameters] provides a formal definition.
- Evidence notes: [[EV_p022_a_real_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p022_a_real_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[Set_A_real|Set A_real]] -> `alias_of`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[CCN-PTRNG]] -> `has_parameter_set`
- [[Digital_Stochastic_Model|Digital Stochastic Model]] -> `has_parameter_set`
- [[EV_p022_a_real_001]] -> `references`
