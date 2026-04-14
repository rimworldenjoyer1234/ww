---
id: input-i-irn
title: I_IRN
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 30
page_end: 31
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.3 INPUTS
requirement_ids:
  - PTRNG.10
  - PTRNG.11
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Output Entropy and Post-Processing Justification
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# I_IRN

## Input description
I_IRN: Output Entropy and Post-Processing Justification 172. This input shall contain all the evidence required to justify the entropy and statistical quality of the internal random numbers produced by the TOE. It shall include the rationale and validation supporting that the internal random numbers achieve a minimum min-entropy per bit of 0.98, as required by the evaluation methodology. 173. The documentation shall clearly describe the post-processing function applied to the raw random numbers, including its algorithmic structure and justification. Whether the function is algorithmic or cryptographic, the corresponding assumptions, analytical arguments, and supporting statistical results shall be provided to demonstrate that the required entropy level is maintained. The tester shall be able to verify that the implemented post-processing matches the declared design and preserves the security guarantees. 174. In particular, this input shall include the concrete evidence necessary to fulfill the requirements established in [PTRNG.10], [PTRNG.11] and their associated specific notes.

## Role in Source Document
This input is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[CCN-HPTRNG]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: [[PTRNG.10]], [[PTRNG.11]]
- Required by: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-HPTRNG]], [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]], [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]], [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]], [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]], [[CCN-PTRNG]], [[HPTRNG.02]], [[PTRNG.06]], [[PTRNG.10]], [[PTRNG.11]], [[PTRNG.17]]
- Inputs: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]], [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]], [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]], [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]], [[HPTRNG.02]], [[PTRNG.06]], [[PTRNG.10]], [[PTRNG.11]], [[PTRNG.17]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p030_i_irn_001]]

## Evidence
- Pages 30 to 31: I_IRN: Output Entropy and Post-Processing Justification 172. This input shall contain all the evidence required to justify the entropy and statistical quality of the internal random numbers produced by the TOE. It shall include the rationale and validation supporting that the internal random numbers achieve a minimum min-entropy per bit of 0.98, as required by the evaluation methodology. 173. The documentation shall clearly describe the post-processing function applied to the raw random numbers, including its algorithmic structure and justification. Whether the function is algorithmic or cr...
- Evidence notes: [[EV_p030_i_irn_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p030_i_irn_001]]
- `supports` -> [[PTRNG.10]]
- `supports` -> [[PTRNG.11]]

## Incoming edges
- [[CCN-HPTRNG]] -> `has_input`
- [[CCN-PTRNG]] -> `has_input`
- [[EV_p030_i_irn_001]] -> `references`
- [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]] -> `requires_input`
- [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]] -> `requires_input`
- [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]] -> `requires_input`
- [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]] -> `requires_input`
- [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]] -> `requires_input`
- [[HPTRNG.02]] -> `requires_input`
- [[PTRNG.06]] -> `requires_input`
- [[PTRNG.10]] -> `requires_input`
- [[PTRNG.11]] -> `requires_input`
- [[PTRNG.17]] -> `requires_input`
