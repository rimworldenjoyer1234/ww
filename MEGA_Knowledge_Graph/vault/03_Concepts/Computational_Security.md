---
id: concept-computational-security
title: Computational Security
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 11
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

# Computational Security

## Definition
28. Since the generation mechanism of DRNGs is fully deterministic, they are ineffective against an attacker with unlimited computational resources if additional input or a reseeding procedure are not supported. An attacker with unlimited computational power would be able to break any DRNG. Consequently, DRNGs generate pseudo-random numbers rather than truly random numbers. 29. The computational security refers to the security against an attacker with bounded computing power. Quantified by the security strength (of cryptographic mechanisms). Therefore, the security of the DRNG relies on the computational security, quantified by its security strength.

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
- Evidence: [[EV_p011_computational_security_001]]

## Evidence
- Pages 11 to 12: 28. Since the generation mechanism of DRNGs is fully deterministic, they are ineffective against an attacker with unlimited computational resources if additional input or a reseeding procedure are not supported. An attacker with unlimited computational power would be able to break any DRNG. Consequently, DRNGs generate pseudo-random numbers rather than truly random numbers. 29. The computational security refers to the security against an attacker with bounded computing power. Quantified by the security strength (of cryptographic mechanisms). Therefore, the security of the DRNG relies on the...
- Evidence notes: [[EV_p011_computational_security_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p011_computational_security_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p011_computational_security_001]] -> `references`
- [[Internal_Random_Numbers|Internal Random Numbers]] -> `related_to`
