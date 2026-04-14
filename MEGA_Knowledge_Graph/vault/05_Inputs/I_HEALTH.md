---
id: input-i-health
title: I_HEALTH
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 31
page_end: 31
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.3 INPUTS
requirement_ids:
  - PTRNG.12
  - PTRNG.13
  - PTRNG.14
  - PTRNG.15
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Health Testing Evidence
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# I_HEALTH

## Input description
I_HEALTH: Health Testing Evidence 175. This input shall include the documentation and evidence necessary to demonstrate that the Start-Up Test, Online Test, and Total Failure Test are correctly implemented and meet the requirements of this methodology. It shall describe each test’s purpose, design, and rationale, with a focus on their ability to detect critical failures or entropy degradation. 176. The input shall justify the alignment of the Online Test with the stochastic model and include simulation methods and results supporting its detection performance. The Total Failure Test design shall be linked to identified failure modes, and the Start-Up Test shall be shown to block output until successful execution. 177. Finally, the alarm logic shall be described, ensuring that the TOE does not output any internal random number if a failure is detected. 178. This input shall support all requirements established in [PTRNG.12], [PTRNG.13], [PTRNG.14], [PTRNG.15] and their associated specific notes.

## Role in Source Document
This input is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[CCN-HPTRNG]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: [[PTRNG.12]], [[PTRNG.13]], [[PTRNG.14]], [[PTRNG.15]]
- Required by: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-HPTRNG]], [[CCN-PTRNG-HEALTH_Alarms|CCN-PTRNG-HEALTH/Alarms]], [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]], [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]], [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]], [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]], [[CCN-PTRNG]], [[HPTRNG.02]], [[PTRNG.06]], [[PTRNG.12]], [[PTRNG.13]], [[PTRNG.14]], [[PTRNG.15]]
- Inputs: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-PTRNG-HEALTH_Alarms|CCN-PTRNG-HEALTH/Alarms]], [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]], [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]], [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]], [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]], [[HPTRNG.02]], [[PTRNG.06]], [[PTRNG.12]], [[PTRNG.13]], [[PTRNG.14]], [[PTRNG.15]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p031_i_health_001]]

## Evidence
- Pages 31 to 31: I_HEALTH: Health Testing Evidence 175. This input shall include the documentation and evidence necessary to demonstrate that the Start-Up Test, Online Test, and Total Failure Test are correctly implemented and meet the requirements of this methodology. It shall describe each test’s purpose, design, and rationale, with a focus on their ability to detect critical failures or entropy degradation. 176. The input shall justify the alignment of the Online Test with the stochastic model and include simulation methods and results supporting its detection performance. The Total Failure Test design s...
- Evidence notes: [[EV_p031_i_health_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p031_i_health_001]]
- `supports` -> [[PTRNG.12]]
- `supports` -> [[PTRNG.13]]
- `supports` -> [[PTRNG.14]]
- `supports` -> [[PTRNG.15]]

## Incoming edges
- [[CCN-HPTRNG]] -> `has_input`
- [[CCN-PTRNG]] -> `has_input`
- [[EV_p031_i_health_001]] -> `references`
- [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]] -> `requires_input`
- [[CCN-PTRNG-HEALTH_Alarms|CCN-PTRNG-HEALTH/Alarms]] -> `requires_input`
- [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]] -> `requires_input`
- [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]] -> `requires_input`
- [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]] -> `requires_input`
- [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]] -> `requires_input`
- [[HPTRNG.02]] -> `requires_input`
- [[PTRNG.06]] -> `requires_input`
- [[PTRNG.12]] -> `requires_input`
- [[PTRNG.13]] -> `requires_input`
- [[PTRNG.14]] -> `requires_input`
- [[PTRNG.15]] -> `requires_input`
