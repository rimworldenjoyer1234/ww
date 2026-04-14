---
id: concept-operational-conditions
title: Operational Conditions
type: concept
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
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Operational Conditions

## Definition
91. Operational conditions are the specific usage modes, procedures and technical requirements needed to ensure that a PTRNG or NPTRNG operates as intended and produces the declared amount of entropy. They define how the operational environment—including hardware platforms, software, and the surrounding system architecture—must be configured and protected and specify the required user privileges. Additionally, they establish the admissible range of environmental conditions under which (usually) the PTRNG can function properly. 92. For NPTRNGs, these conditions are stricter because entropy depends heavily on the software environment, OS, and host security, requiring conservative worst- case estimates. PTRNGs rely primarily on physical hardware parameters, which are more stable. 93. Operational conditions become part of user guidance. Designers must provide evaluators with the operational conditions under which the PTRNG or NPTRNG meets its security and entropy requirements. 94. Aside from environmental conditions—which refer to external physical factors— operational conditions also encompass controllable system parameters such as enabled features, clock configurations, power modes, and interface selections.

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
- Evidence: [[EV_p019_operational_conditions_001]]

## Evidence
- Pages 19 to 19: 91. Operational conditions are the specific usage modes, procedures and technical requirements needed to ensure that a PTRNG or NPTRNG operates as intended and produces the declared amount of entropy. They define how the operational environment—including hardware platforms, software, and the surrounding system architecture—must be configured and protected and specify the required user privileges. Additionally, they establish the admissible range of environmental conditions under which (usually) the PTRNG can function properly. 92. For NPTRNGs, these conditions are stricter because entropy d...
- Evidence notes: [[EV_p019_operational_conditions_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p019_operational_conditions_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p019_operational_conditions_001]] -> `references`
