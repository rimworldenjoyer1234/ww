---
id: evidence-concept-operational-conditions
title: EV_p019_operational_conditions_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 19
page_end: 19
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
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - Operational Conditions
---

# EV_p019_operational_conditions_001

## Evidence text
91. Operational conditions are the specific usage modes, procedures and technical requirements needed to ensure that a PTRNG or NPTRNG operates as intended and produces the declared amount of entropy. They define how the operational environment—including hardware platforms, software, and the surrounding system architecture—must be configured and protected and specify the required user privileges. Additionally, they establish the admissible range of environmental conditions under which (usually) the PTRNG can function properly. 92. For NPTRNGs, these conditions are stricter because entropy depends heavily on the software environment, OS, and host security, requiring conservative worst- case estimates. PTRNGs rely primarily on physical hardware parameters, which are more stable. 93. Operational conditions become part of user guidance. Designers must provide evaluators with the operational conditions under which the PTRNG or NPTRNG meets its security and entropy requirements. 94. Aside from environmental conditions—which refer to external physical factors— operational conditions also encompass controllable system parameters such as enabled features, clock configurations, power modes, and interface selections.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY. It supports [[Operational_Conditions|Operational Conditions]].

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Operational_Conditions|Operational Conditions]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Operational_Conditions|Operational Conditions]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Operational_Conditions|Operational Conditions]]

## Incoming edges
- [[Operational_Conditions|Operational Conditions]] -> `evidenced_by`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
