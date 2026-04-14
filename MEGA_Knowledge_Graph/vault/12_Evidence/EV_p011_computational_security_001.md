---
id: evidence-concept-computational-security
title: EV_p011_computational_security_001
type: evidence_chunk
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
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - Computational Security
---

# EV_p011_computational_security_001

## Evidence text
28. Since the generation mechanism of DRNGs is fully deterministic, they are ineffective against an attacker with unlimited computational resources if additional input or a reseeding procedure are not supported. An attacker with unlimited computational power would be able to break any DRNG. Consequently, DRNGs generate pseudo-random numbers rather than truly random numbers. 29. The computational security refers to the security against an attacker with bounded computing power. Quantified by the security strength (of cryptographic mechanisms). Therefore, the security of the DRNG relies on the computational security, quantified by its security strength.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY. It supports [[Computational_Security|Computational Security]].

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Computational_Security|Computational Security]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Computational_Security|Computational Security]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Computational_Security|Computational Security]]

## Incoming edges
- [[Computational_Security|Computational Security]] -> `evidenced_by`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
