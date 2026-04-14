---
id: input-i-val
title: I_VAL
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 30
page_end: 30
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.3 INPUTS
requirement_ids:
  - PTRNG.07
  - PTRNG.08
  - PTRNG.09
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Stochastic Model Validation Report
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# I_VAL

## Input description
I_VAL: Stochastic Model Validation Report 169. This input shall provide the experimental and statistical evidence necessary to validate the stochastic model defined in I_SM. It shall demonstrate that the model’s assumptions are consistent with the actual behavior of the noise source and that its parameters have been estimated from real data under representative operational conditions. 170. It shall also include all procedures, tools, and datasets used to justify that the stochastic model provides a conservative and defensible estimate of the min- entropy per raw random number bit. This includes empirical validation of model assumptions, estimation of physical parameters, and attempts to refute the entropy claim through tailored statistical methods. 171. All in all, this input shall include the concrete evidence necessary to fulfill each requirement established in in [PTRNG.07], [PTRNG.08], [PTRNG.09], and their associated specific notes.

## Role in Source Document
This input is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[CCN-HPTRNG]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: [[PTRNG.07]], [[PTRNG.08]], [[PTRNG.09]]
- Required by: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-HPTRNG]], [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]], [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]], [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]], [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]], [[CCN-PTRNG]], [[HPTRNG.02]], [[PTRNG.07]], [[PTRNG.08]], [[PTRNG.09]], [[PTRNG.17]]
- Inputs: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]], [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]], [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]], [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]], [[HPTRNG.02]], [[PTRNG.07]], [[PTRNG.08]], [[PTRNG.09]], [[PTRNG.17]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p030_i_val_001]]

## Evidence
- Pages 30 to 30: I_VAL: Stochastic Model Validation Report 169. This input shall provide the experimental and statistical evidence necessary to validate the stochastic model defined in I_SM. It shall demonstrate that the model’s assumptions are consistent with the actual behavior of the noise source and that its parameters have been estimated from real data under representative operational conditions. 170. It shall also include all procedures, tools, and datasets used to justify that the stochastic model provides a conservative and defensible estimate of the min- entropy per raw random number bit. This incl...
- Evidence notes: [[EV_p030_i_val_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p030_i_val_001]]
- `supports` -> [[PTRNG.07]]
- `supports` -> [[PTRNG.08]]
- `supports` -> [[PTRNG.09]]

## Incoming edges
- [[CCN-HPTRNG]] -> `has_input`
- [[CCN-PTRNG]] -> `has_input`
- [[EV_p030_i_val_001]] -> `references`
- [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]] -> `requires_input`
- [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]] -> `requires_input`
- [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]] -> `requires_input`
- [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]] -> `requires_input`
- [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]] -> `requires_input`
- [[HPTRNG.02]] -> `requires_input`
- [[PTRNG.07]] -> `requires_input`
- [[PTRNG.08]] -> `requires_input`
- [[PTRNG.09]] -> `requires_input`
- [[PTRNG.17]] -> `requires_input`
