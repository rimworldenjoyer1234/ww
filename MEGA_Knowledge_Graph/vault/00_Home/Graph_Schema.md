---
id: graph-schema
title: Graph Schema
type: dashboard
source_document: MEGA
source_file: mega.pdf
page_start: 1
page_end: 143
section_refs: []
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - dashboard
status: grounded
needs_review: false
explicit_relations_verified: true
---

# Graph Schema

## Node Type Counts
- `annex`: `2`
- `boundary`: `2`
- `component`: `16`
- `concept`: `113`
- `document`: `3`
- `evaluation_task`: `19`
- `evaluation_test`: `59`
- `evidence_chunk`: `814`
- `figure`: `22`
- `function`: `14`
- `functionality_class`: `5`
- `input`: `21`
- `mechanism`: `4`
- `methodology`: `1`
- `model`: `5`
- `note`: `88`
- `parameter_set`: `3`
- `procedure`: `14`
- `property`: `7`
- `requirement`: `61`
- `section`: `260`
- `security_property`: `3`
- `standard`: `10`
- `state_component`: `11`
- `table`: `66`
- `term_alias`: `5`

## Relation Type Counts
- `alias_of`: `5`
- `aligned_with`: `5`
- `based_on`: `2`
- `composed_of`: `7`
- `constrained_by`: `175`
- `constrains`: `1`
- `defines`: `57`
- `depends_on`: `5`
- `described_in`: `323`
- `evidenced_by`: `814`
- `has_boundary`: `2`
- `has_class`: `5`
- `has_component`: `10`
- `has_figure`: `25`
- `has_function`: `7`
- `has_glossary_term`: `228`
- `has_input`: `37`
- `has_mechanism`: `3`
- `has_model`: `3`
- `has_note`: `346`
- `has_parameter_set`: `6`
- `has_procedure`: `2`
- `has_property`: `5`
- `has_requirement`: `183`
- `has_section`: `261`
- `has_state_component`: `11`
- `has_table`: `75`
- `has_task`: `38`
- `has_test`: `118`
- `includes`: `1603`
- `inspired_by`: `2`
- `is_distinct_from`: `1`
- `leads_to`: `1`
- `maps_to`: `8`
- `may_coincide_with`: `1`
- `may_depend_on`: `2`
- `may_use`: `1`
- `outputs`: `7`
- `part_of`: `693`
- `partially_equivalent_to`: `3`
- `produces`: `1`
- `protects`: `1`
- `references`: `915`
- `related_to`: `45`
- `requires`: `1`
- `requires_input`: `206`
- `reseeds_with`: `1`
- `same_as`: `1`
- `summarizes`: `191`
- `supports`: `37`
- `tailored_to`: `1`
- `tests`: `4`
- `traces`: `19`
- `tracks`: `1`
- `updates`: `1`
- `uses`: `18`
- `uses_postprocessing`: `1`
- `validated_by`: `64`
- `validates`: `64`

## Schema Sketch
```mermaid
graph LR
    M["methodology"] --> C["functionality_class"]
    C --> I["input"]
    C --> R["requirement"]
    C --> T["evaluation_task"]
    T --> X["evaluation_test"]
    X --> E["evidence_chunk"]
    C --> K["component / model / property"]
    M --> S["standard / reference"]
```

## Evidence
- Primary methodology evidence: [[EV_p008_mega_001]]
