---
id: property-enhanced-forward-secrecy
title: Enhanced Forward Secrecy
type: property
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
  - property
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Enhanced Forward Secrecy

## Definition
44. In the context of the CCN-EDRNG functionality class, enhanced forward secrecy ensures that knowledge about subsequent output values cannot be derived with practical computational effort from the knowledge of the current internal state of the EDRNG. 45. The enhanced forward secrecy requirement can only be achieved using fresh entropy. Unlike forward secrecy and backward secrecy as well as enhanced backward secrecy, enhanced forward secrecy rests entirely on the capability of inserting as much entropy as is required to make the prediction of future outputs infeasible. 46. This concept is conceptually similar to the prediction resistance concept from employed by NIST.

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
- Evidence: [[EV_p013_enhanced_forward_secrecy_001]]

## Evidence
- Pages 13 to 13: 44. In the context of the CCN-EDRNG functionality class, enhanced forward secrecy ensures that knowledge about subsequent output values cannot be derived with practical computational effort from the knowledge of the current internal state of the EDRNG. 45. The enhanced forward secrecy requirement can only be achieved using fresh entropy. Unlike forward secrecy and backward secrecy as well as enhanced backward secrecy, enhanced forward secrecy rests entirely on the capability of inserting as much entropy as is required to make the prediction of future outputs infeasible. 46. This concept is...
- Evidence notes: [[EV_p013_enhanced_forward_secrecy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p013_enhanced_forward_secrecy_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p013_enhanced_forward_secrecy_001]] -> `references`
- [[CCN-EDRNG]] -> `related_to`
