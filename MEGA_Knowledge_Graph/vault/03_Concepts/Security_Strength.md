---
id: property-security-strength
title: Security Strength
type: property
source_document: MEGA
source_file: mega.pdf
page_start: 21
page_end: 21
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
  - property
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Security Strength

## Definition
109. Security strength is usually expressed according to the attack complexity required to break a concrete cryptographic mechanism; therefore, an attack complexity of 𝑛𝑛 bits means that it takes 2𝑛𝑛 operations to perform the attack. 110. The size of the effective internal state is related to the security strength of the DRNG.

## Role in Source Document
This property is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p021_security_strength_001]]

## Evidence
- Pages 21 to 21: 109. Security strength is usually expressed according to the attack complexity required to break a concrete cryptographic mechanism; therefore, an attack complexity of 𝑛𝑛 bits means that it takes 2𝑛𝑛 operations to perform the attack. 110. The size of the effective internal state is related to the security strength of the DRNG.
- Evidence notes: [[EV_p021_security_strength_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p021_security_strength_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[CCN-DRNG]] -> `has_property`
- [[CCN-EDRNG]] -> `has_property`
- [[EV_p021_security_strength_001]] -> `references`
