---
id: evidence-sp90a-component-entropy-source
title: EV_90A_p011_entropy_source_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 11
page_end: 11
section_refs:
  - 4 Terms and Definitions
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - Entropy Source
---

# EV_90A_p011_entropy_source_001

## Evidence text
NIST Special Publication (SP) 800-90B [SP 800-90B] provides guidance on designing and validating entropy sources. SP 800-90C [SP 800-90C] provides guidance on the construction of an RBG from a randomness source and an approved DRBG mechanism from this document (i.e., SP 800-90A).

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 4 Terms and Definitions. It supports [[Entropy_Source|Entropy Source]].

## Relations
- Parent: [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[Entropy_Source|Entropy Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Entropy_Source|Entropy Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Entropy_Source|Entropy Source]]

## Incoming edges
- [[Entropy_Source|Entropy Source]] -> `evidenced_by`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
