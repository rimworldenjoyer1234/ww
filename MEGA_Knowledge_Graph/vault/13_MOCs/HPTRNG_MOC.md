---
id: hptrng_moc
title: CCN-HPTRNG MOC
type: moc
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
  - moc
status: grounded
needs_review: false
explicit_relations_verified: true
---

# CCN-HPTRNG MOC

- Class note: [[CCN-HPTRNG]]

## Class Graph
```mermaid
graph TD
    CCN-HPTRNG["CCN-HPTRNG"]
    CCN-HPTRNG --> I_HPTRNG["I_HPTRNG"]
    CCN-HPTRNG --> CCN-HPTRNG-DESIGN["CCN-HPTRNG-DESIGN"]
    CCN-HPTRNG --> CCN-HPTRNG-POSTPROCESSING["CCN-HPTRNG-POSTPROCESSING"]
    CCN-HPTRNG --> CCN-HPTRNG-SOURCE["CCN-HPTRNG-SOURCE"]
    CCN-HPTRNG --> CCN-HPTRNG-DESIGN_COMPOSITEDESIGN["CCN-HPTRNG-DESIGN/CompositeDesign"]
    CCN-HPTRNG --> CCN-HPTRNG-POSTPROCESSING_DRNG["CCN-HPTRNG-POSTPROCESSING/DRNG"]
    CCN-HPTRNG --> CCN-HPTRNG-POSTPROCESSING_ENTROPYINJECTION["CCN-HPTRNG-POSTPROCESSING/EntropyInjection"]
    CCN-HPTRNG --> CCN-HPTRNG-SOURCE_PTRNG["CCN-HPTRNG-SOURCE/PTRNG"]
```

## Inputs
- [[I_HPTRNG]]

## Requirements
- [[HPTRNG.01]]
- [[HPTRNG.02]]
- [[HPTRNG.03]]
- [[HPTRNG.04]]

## Evaluation Tasks
- [[CCN-HPTRNG-DESIGN]]
- [[CCN-HPTRNG-POSTPROCESSING]]
- [[CCN-HPTRNG-SOURCE]]

## Evaluation Tests
- [[CCN-HPTRNG-DESIGN_CompositeDesign|CCN-HPTRNG-DESIGN/CompositeDesign]]
- [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]]
- [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]]
- [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]]

## Evidence
- Evidence anchor: [[EV_p066_ccn_hptrng_001]]
