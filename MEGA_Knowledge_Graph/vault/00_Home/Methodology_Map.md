---
id: methodology-map
title: Methodology Map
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

# Methodology Map

## Global Methodology Graph
```mermaid
graph TD
    MEGA["MEGA"]
    MEGA --> CCN-DRNG["CCN-DRNG"]
    MEGA --> CCN-EDRNG["CCN-EDRNG"]
    MEGA --> CCN-HPTRNG["CCN-HPTRNG"]
    MEGA --> CCN-NPTRNG["CCN-NPTRNG"]
    MEGA --> CCN-PTRNG["CCN-PTRNG"]
    MEGA -. crosswalk .-> SP80090BDOC["SP 800-90B"]
    MEGA -. crosswalk .-> SP80090ADOC["SP 800-90A"]
    SP80090ADOC -. related .-> SP80090BDOC["SP 800-90B"]
```

## Evaluation Workflow
```mermaid
graph TD
    CLASS["Functionality Class"] --> INPUT["Input"]
    CLASS --> TASK["Evaluation Task"]
    TASK --> TEST["Evaluation Test"]
    TEST --> REQ["Requirement"]
    REQ --> EV["Evidence Chunk"]
```

## RNG Stage Flow
```mermaid
graph LR
    INTERMEDIATE_RANDOM_NUMBERS["Intermediate Random Numbers"]
    INTERNAL_RANDOM_NUMBERS["Internal Random Numbers"]
    RAW_RANDOM_NUMBERS["Raw Random Numbers"]
    RAW_RANDOM_SIGNAL["Raw Random Signal"]
    SEED_MATERIAL["Seed Material"]
    SEED_MATERIAL["Seed Material"]
    RAW_RANDOM_SIGNAL --> RAW_RANDOM_NUMBERS
    RAW_RANDOM_NUMBERS --> INTERMEDIATE_RANDOM_NUMBERS
    INTERMEDIATE_RANDOM_NUMBERS --> INTERNAL_RANDOM_NUMBERS
    INTERNAL_RANDOM_NUMBERS --> SEED_MATERIAL
```

## Standards Alignment
```mermaid
graph TD
    MEGA["MEGA"]
    MEGA --> AIS-20["AIS-20"]
    MEGA --> AIS-31["AIS-31"]
    MEGA --> CCN-MEGA-EV["CCN-MEGA-EV"]
    MEGA --> CCN-MEMEC["CCN-MEMeC"]
    MEGA --> CCN-STIC-221["CCN-STIC-221"]
    MEGA --> FCRNG["FCRNG"]
    MEGA --> JEPROC["JEPROC"]
    MEGA --> SP_800-90A["SP 800-90A"]
    MEGA --> SP_800-90B["SP 800-90B"]
    MEGA --> SP_800-90C["SP 800-90C"]
    SP_800-90B_SOURCE_DOCUMENT["SP 800-90B Source Document"]
    MEGA --> SP_800-90B_SOURCE_DOCUMENT
    SP_800-90A["SP 800-90A"]
    MEGA --> SP_800-90A
```

## Evidence
- Primary methodology evidence: [[EV_p008_mega_001]]
