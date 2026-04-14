---
id: model-drng-formal-model
title: DRNG Formal Model
type: model
source_document: MEGA
source_file: mega.pdf
page_start: 12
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
  - model
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# DRNG Formal Model

## Definition
36. The DRNG Formal Model mathematically describes the CCN-DRNG algorithmic structure by a 9-tuple. The 9-tuple is composed of the following parameters, (𝑆𝑆, 𝑆𝑆𝑟𝑟𝑟𝑟𝑟𝑟 , 𝑅𝑅, 𝐴𝐴, 𝐼𝐼, 𝜙𝜙, 𝜙𝜙𝑟𝑟𝑟𝑟𝑟𝑟 , 𝜙𝜙0 , 𝜓𝜓). The meaning of these parameters is described in paragraph 129 of [FCRNG]. 37. The DRNG Formal Model also provides a mathematical description of the seeding procedure, which is defined as a 4-tuple, (𝑆𝑆𝑆𝑆, 𝑃𝑃𝑃𝑃, 𝑆𝑆, 𝜙𝜙𝑠𝑠𝑠𝑠𝑠𝑠𝑠𝑠 ) and follows the structure and interpretation presented in paragraph 143 and the subsequent paragraphs of [FCRNG]. 38. When applicable, the DRNG Formal Model likewise provides a mathematical description of the reseeding procedure, defined as a 4-tuple (𝑆𝑆𝑆𝑆, 𝑃𝑃𝑃𝑃, 𝑆𝑆, 𝜙𝜙𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 ), which follows the structure and interpretation outlined in paragraph 147 and the subsequent paragraphs of [FCRNG]. 39. The parameters 𝑆𝑆, 𝑆𝑆𝑟𝑟𝑟𝑟𝑟𝑟 , 𝑅𝑅, 𝐴𝐴, 𝐼𝐼 are sets of possible values for different variables or states and the parameters 𝜙𝜙, 𝜙𝜙𝑟𝑟𝑟𝑟𝑟𝑟 , 𝜙𝜙0 , 𝜓𝜓 are functions or mappings defining the DRNG functioning.

## Role in Source Document
This model is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p012_drng_formal_model_001]]

## Evidence
- Pages 12 to 13: 36. The DRNG Formal Model mathematically describes the CCN-DRNG algorithmic structure by a 9-tuple. The 9-tuple is composed of the following parameters, (𝑆𝑆, 𝑆𝑆𝑟𝑟𝑟𝑟𝑟𝑟 , 𝑅𝑅, 𝐴𝐴, 𝐼𝐼, 𝜙𝜙, 𝜙𝜙𝑟𝑟𝑟𝑟𝑟𝑟 , 𝜙𝜙0 , 𝜓𝜓). The meaning of these parameters is described in paragraph 129 of [FCRNG]. 37. The DRNG Formal Model also provides a mathematical description of the seeding procedure, which is defined as a 4-tuple, (𝑆𝑆𝑆𝑆, 𝑃𝑃𝑃𝑃, 𝑆𝑆, 𝜙𝜙𝑠𝑠𝑠𝑠𝑠𝑠𝑠𝑠 ) and follows the structure and interpretation presented in paragraph 143 and the subsequent paragraphs of [FCRNG]. 38. When applicable, the DRNG Formal Model likew...
- Evidence notes: [[EV_p012_drng_formal_model_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p012_drng_formal_model_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[CCN-DRNG]] -> `has_model`
- [[EV_p012_drng_formal_model_001]] -> `references`
- [[Health_Tests|Health Tests]] -> `related_to`
