---
id: ptrng_moc
title: CCN-PTRNG MOC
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

# CCN-PTRNG MOC

- Class note: [[CCN-PTRNG]]

## Class Graph
```mermaid
graph TD
    CCN-PTRNG["CCN-PTRNG"]
    CCN-PTRNG --> I_HEALTH["I_HEALTH"]
    CCN-PTRNG --> I_IMP["I_IMP"]
    CCN-PTRNG --> I_IRN["I_IRN"]
    CCN-PTRNG --> I_SM["I_SM"]
    CCN-PTRNG --> I_TDS["I_TDS"]
    CCN-PTRNG --> I_TEST["I_TEST"]
    CCN-PTRNG --> CCN-PTRNG-BLACKBOX["CCN-PTRNG-BLACKBOX"]
    CCN-PTRNG --> CCN-PTRNG-CONDITIONING["CCN-PTRNG-CONDITIONING"]
    CCN-PTRNG --> CCN-PTRNG-DESIGN["CCN-PTRNG-DESIGN"]
    CCN-PTRNG --> CCN-PTRNG-HEALTH["CCN-PTRNG-HEALTH"]
    CCN-PTRNG --> CCN-PTRNG-MODEL["CCN-PTRNG-MODEL"]
    CCN-PTRNG --> CCN-PTRNG-MODELVAL["CCN-PTRNG-MODELVAL"]
    CCN-PTRNG --> CCN-PTRNG-BLACKBOX_90B["CCN-PTRNG-BLACKBOX/90B"]
    CCN-PTRNG --> CCN-PTRNG-BLACKBOX_AIS31["CCN-PTRNG-BLACKBOX/AIS31"]
    CCN-PTRNG --> CCN-PTRNG-CONDITIONING_CONFORMITY["CCN-PTRNG-CONDITIONING/Conformity"]
    CCN-PTRNG --> CCN-PTRNG-CONDITIONING_INTERNALENTROPY["CCN-PTRNG-CONDITIONING/InternalEntropy"]
    CCN-PTRNG --> CCN-PTRNG-DESIGN_BLOCKDESIGN["CCN-PTRNG-DESIGN/BlockDesign"]
    CCN-PTRNG --> CCN-PTRNG-DESIGN_HWDESIGN["CCN-PTRNG-DESIGN/HWDesign"]
    CCN-PTRNG --> CCN-PTRNG-HEALTH_ALARMS["CCN-PTRNG-HEALTH/Alarms"]
    CCN-PTRNG --> CCN-PTRNG-HEALTH_ONLINETEST["CCN-PTRNG-HEALTH/OnlineTest"]
    CCN-PTRNG --> ANALOG_NOISE_SOURCE["Analog Noise Source"]
    CCN-PTRNG --> DIGITIZER["Digitizer"]
    CCN-PTRNG --> POST-PROCESSING_COMPONENT["Post-Processing Component"]
    CCN-PTRNG --> HEALTH_TESTS["Health Tests"]
    CCN-PTRNG --> ANALOG_STOCHASTIC_MODEL["Analog Stochastic Model"]
    CCN-PTRNG --> DIGITAL_STOCHASTIC_MODEL["Digital Stochastic Model"]
```

## Inputs
- [[I_HEALTH]]
- [[I_IMP]]
- [[I_IRN]]
- [[I_SM]]
- [[I_TDS]]
- [[I_TEST]]
- [[I_VAL]]

## Requirements
- [[PTRNG.01]]
- [[PTRNG.02]]
- [[PTRNG.03]]
- [[PTRNG.04]]
- [[PTRNG.05]]
- [[PTRNG.06]]
- [[PTRNG.07]]
- [[PTRNG.08]]
- [[PTRNG.09]]
- [[PTRNG.10]]
- [[PTRNG.11]]
- [[PTRNG.12]]
- [[PTRNG.13]]
- [[PTRNG.14]]
- [[PTRNG.15]]
- [[PTRNG.16]]
- [[PTRNG.17]]

## Evaluation Tasks
- [[CCN-PTRNG-BLACKBOX]]
- [[CCN-PTRNG-CONDITIONING]]
- [[CCN-PTRNG-DESIGN]]
- [[CCN-PTRNG-HEALTH]]
- [[CCN-PTRNG-MODEL]]
- [[CCN-PTRNG-MODELVAL]]

## Evaluation Tests
- [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]]
- [[CCN-PTRNG-BLACKBOX_AIS31|CCN-PTRNG-BLACKBOX/AIS31]]
- [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]]
- [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]]
- [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]]
- [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]]
- [[CCN-PTRNG-HEALTH_Alarms|CCN-PTRNG-HEALTH/Alarms]]
- [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]]
- [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]]
- [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]]
- [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]]
- [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]]
- [[CCN-PTRNG-MODEL_ModelEntropy|CCN-PTRNG-MODEL/ModelEntropy]]
- [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]]
- [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]]
- [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]]
- [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]]

## Evidence
- Evidence anchor: [[EV_p026_ccn_ptrng_001]]
