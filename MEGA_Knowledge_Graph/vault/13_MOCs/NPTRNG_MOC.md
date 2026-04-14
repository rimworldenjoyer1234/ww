---
id: nptrng_moc
title: CCN-NPTRNG MOC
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

# CCN-NPTRNG MOC

- Class note: [[CCN-NPTRNG]]

## Class Graph
```mermaid
graph TD
    CCN-NPTRNG["CCN-NPTRNG"]
    CCN-NPTRNG --> I_ENT["I_ENT"]
    CCN-NPTRNG --> I_ENT_NP["I_ENT_NP"]
    CCN-NPTRNG --> I_HEALTH_NP["I_HEALTH_NP"]
    CCN-NPTRNG --> I_IMP_NP["I_IMP_NP"]
    CCN-NPTRNG --> I_TDS_NP["I_TDS_NP"]
    CCN-NPTRNG --> I_TEST_NP["I_TEST_NP"]
    CCN-NPTRNG --> CCN-NPTRNG-BLACKBOX["CCN-NPTRNG-BLACKBOX"]
    CCN-NPTRNG --> CCN-NPTRNG-DESIGN["CCN-NPTRNG-DESIGN"]
    CCN-NPTRNG --> CCN-NPTRNG-ENTROPY["CCN-NPTRNG-ENTROPY"]
    CCN-NPTRNG --> CCN-NPTRNG-HEALTH["CCN-NPTRNG-HEALTH"]
    CCN-NPTRNG --> CCN-NPTRNG-DESIGN_DRNG["CCN-NPTRNG-DESIGN/DRNG"]
    CCN-NPTRNG --> CCN-NPTRNG-DESIGN_ENTROPYPOOL["CCN-NPTRNG-DESIGN/EntropyPool"]
    CCN-NPTRNG --> CCN-NPTRNG-DESIGN_SOURCES["CCN-NPTRNG-DESIGN/Sources"]
    CCN-NPTRNG --> CCN-NPTRNG-ENTROPY_HEURISTICANALYSIS["CCN-NPTRNG-ENTROPY/HeuristicAnalysis"]
    CCN-NPTRNG --> CCN-NPTRNG-ENTROPY_INTERNALENTROPY["CCN-NPTRNG-ENTROPY/InternalEntropy"]
    CCN-NPTRNG --> CCN-NPTRNG-HEALTH_ALARMS["CCN-NPTRNG-HEALTH/Alarms"]
    CCN-NPTRNG --> CCN-NPTRNG-HEALTH_CONTINUOUSTEST["CCN-NPTRNG-HEALTH/ContinuousTest"]
    CCN-NPTRNG --> CCN-NPTRNG-HEALTH_STARTUP["CCN-NPTRNG-HEALTH/StartUp"]
    CCN-NPTRNG --> ENTROPY_POOL["Entropy Pool"]
    CCN-NPTRNG --> ENTROPY_COUNTER["Entropy Counter"]
    CCN-NPTRNG --> MIXING_FUNCTION["Mixing Function"]
```

## Inputs
- [[I_ENT]]
- [[I_ENT_NP]]
- [[I_HEALTH_NP]]
- [[I_IMP_NP]]
- [[I_TDS_NP]]
- [[I_TEST_NP]]

## Requirements
- [[NPTRNG.01]]
- [[NPTRNG.02]]
- [[NPTRNG.03]]
- [[NPTRNG.04]]
- [[NPTRNG.05]]
- [[NPTRNG.06]]
- [[NPTRNG.07]]
- [[NPTRNG.08]]
- [[NPTRNG.09]]

## Evaluation Tasks
- [[CCN-NPTRNG-BLACKBOX]]
- [[CCN-NPTRNG-DESIGN]]
- [[CCN-NPTRNG-ENTROPY]]
- [[CCN-NPTRNG-HEALTH]]

## Evaluation Tests
- [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]]
- [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]]
- [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]]
- [[CCN-NPTRNG-ENTROPY_HeuristicAnalysis|CCN-NPTRNG-ENTROPY/HeuristicAnalysis]]
- [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]]
- [[CCN-NPTRNG-HEALTH_Alarms|CCN-NPTRNG-HEALTH/Alarms]]
- [[CCN-NPTRNG-HEALTH_ContinuousTest|CCN-NPTRNG-HEALTH/ContinuousTest]]
- [[CCN-NPTRNG-HEALTH_StartUp|CCN-NPTRNG-HEALTH/StartUp]]

## Evidence
- Evidence anchor: [[EV_p076_ccn_nptrng_001]]
