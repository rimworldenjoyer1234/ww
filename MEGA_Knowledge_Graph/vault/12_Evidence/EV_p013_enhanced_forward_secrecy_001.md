---
id: evidence-property-enhanced-forward-secrecy
title: EV_p013_enhanced_forward_secrecy_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 13
page_end: 13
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
  - Enhanced Forward Secrecy
---

# EV_p013_enhanced_forward_secrecy_001

## Evidence text
44. In the context of the CCN-EDRNG functionality class, enhanced forward secrecy ensures that knowledge about subsequent output values cannot be derived with practical computational effort from the knowledge of the current internal state of the EDRNG. 45. The enhanced forward secrecy requirement can only be achieved using fresh entropy. Unlike forward secrecy and backward secrecy as well as enhanced backward secrecy, enhanced forward secrecy rests entirely on the capability of inserting as much entropy as is required to make the prediction of future outputs infeasible. 46. This concept is conceptually similar to the prediction resistance concept from employed by NIST.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY. It supports [[Enhanced_Forward_Secrecy|Enhanced Forward Secrecy]].

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Enhanced_Forward_Secrecy|Enhanced Forward Secrecy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Enhanced_Forward_Secrecy|Enhanced Forward Secrecy]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Enhanced_Forward_Secrecy|Enhanced Forward Secrecy]]

## Incoming edges
- [[Enhanced_Forward_Secrecy|Enhanced Forward Secrecy]] -> `evidenced_by`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
