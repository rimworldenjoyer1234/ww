---
id: input-i-sm
title: I_SM
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 29
page_end: 30
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.3 INPUTS
requirement_ids:
  - PTRNG.03
  - PTRNG.04
  - PTRNG.05
  - PTRNG.06
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Stochastic Model
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# I_SM

## Input description
I_SM: Stochastic Model 164. The design of a PTRNG critically depends on the stochastic behavior of its noise source. This input shall include the complete stochastic model developed by the vendor to describe the behavior of the TOE, which serves as the foundation for its evaluation. 165. To ensure that randomness is modeled from its physical origin, the stochastic modeling shall be structured in two parts: an Analog Stochastic Model that characterizes the analog noise source based on the physical phenomenon, and a Digital Stochastic Model that incorporates the digitization process to describe the generation of raw random numbers. 166. In addition to the models themselves, this input shall include a method to derive a conservative lower bound for the min-entropy per raw random number, consistent with the assumptions and structure of the Digital Stochastic Model. The bound may be obtained through analytical derivation or technically justified simulation. 167. The input shall also include the identification of the sets of the stochastic model parameter space for which the entropy of the internal random numbers meets the required threshold. These sets shall be formally defined based on the instantiated model, the entropy estimation method, and the effect of the post- processing function. 168. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [PTRNG.03], [PTRNG.04], [PTRNG.05], [PTRNG.06], and their associated specific notes.

## Role in Source Document
This input is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[CCN-HPTRNG]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: [[PTRNG.03]], [[PTRNG.04]], [[PTRNG.05]], [[PTRNG.06]]
- Required by: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-HPTRNG]], [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]], [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]], [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]], [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]], [[CCN-PTRNG-MODEL_ModelEntropy|CCN-PTRNG-MODEL/ModelEntropy]], [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]], [[CCN-PTRNG]], [[HPTRNG.02]], [[PTRNG.03]], [[PTRNG.04]], [[PTRNG.05]], [[PTRNG.06]], [[PTRNG.07]], [[PTRNG.08]]
- Inputs: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]], [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]], [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]], [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]], [[CCN-PTRNG-MODEL_ModelEntropy|CCN-PTRNG-MODEL/ModelEntropy]], [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]], [[HPTRNG.02]], [[PTRNG.03]], [[PTRNG.04]], [[PTRNG.05]], [[PTRNG.06]], [[PTRNG.07]], [[PTRNG.08]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p029_i_sm_001]]

## Evidence
- Pages 29 to 30: I_SM: Stochastic Model 164. The design of a PTRNG critically depends on the stochastic behavior of its noise source. This input shall include the complete stochastic model developed by the vendor to describe the behavior of the TOE, which serves as the foundation for its evaluation. 165. To ensure that randomness is modeled from its physical origin, the stochastic modeling shall be structured in two parts: an Analog Stochastic Model that characterizes the analog noise source based on the physical phenomenon, and a Digital Stochastic Model that incorporates the digitization process to descri...
- Evidence notes: [[EV_p029_i_sm_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p029_i_sm_001]]
- `supports` -> [[PTRNG.03]]
- `supports` -> [[PTRNG.04]]
- `supports` -> [[PTRNG.05]]
- `supports` -> [[PTRNG.06]]

## Incoming edges
- [[CCN-HPTRNG]] -> `has_input`
- [[CCN-PTRNG]] -> `has_input`
- [[EV_p029_i_sm_001]] -> `references`
- [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]] -> `requires_input`
- [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]] -> `requires_input`
- [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]] -> `requires_input`
- [[CCN-PTRNG-MODEL_ModelEntropy|CCN-PTRNG-MODEL/ModelEntropy]] -> `requires_input`
- [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]] -> `requires_input`
- [[CCN-PTRNG-MODELVAL_Assumptions|CCN-PTRNG-MODELVAL/Assumptions]] -> `requires_input`
- [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]] -> `requires_input`
- [[HPTRNG.02]] -> `requires_input`
- [[PTRNG.03]] -> `requires_input`
- [[PTRNG.04]] -> `requires_input`
- [[PTRNG.05]] -> `requires_input`
- [[PTRNG.06]] -> `requires_input`
- [[PTRNG.07]] -> `requires_input`
- [[PTRNG.08]] -> `requires_input`
