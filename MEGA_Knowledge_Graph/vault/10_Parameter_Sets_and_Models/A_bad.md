---
id: parameter_set-a-bad
title: A_bad
type: parameter_set
source_document: MEGA
source_file: mega.pdf
page_start: 21
page_end: 22
section_refs:
  - 1 INTRODUCTION
  - 1.4 GLOSSARY
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Set A_bad
  - Set 𝑨𝑨𝒃𝒃𝒃𝒃𝒃𝒃
tags:
  - mega
  - parameter_set
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# A_bad

## Definition
118. The set 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 is defined as the complement of 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 ; that is, it comprises the set of values of the physical parameters and design parameters of the stochastic model for which the min-entropy per internal random bit is not sufficient. 119. Note 18 [Good Parameters] provides a formal definition.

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
- Evidence: [[EV_p021_a_bad_001]]

## Evidence
- Pages 21 to 22: 118. The set 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 is defined as the complement of 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 ; that is, it comprises the set of values of the physical parameters and design parameters of the stochastic model for which the min-entropy per internal random bit is not sufficient. 119. Note 18 [Good Parameters] provides a formal definition.
- Evidence notes: [[EV_p021_a_bad_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p021_a_bad_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[Set_A_bad|Set A_bad]] -> `alias_of`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[CCN-PTRNG]] -> `has_parameter_set`
- [[Digital_Stochastic_Model|Digital Stochastic Model]] -> `has_parameter_set`
- [[EV_p021_a_bad_001]] -> `references`
