---
id: input-i-imp-drng
title: I_IMP_DRNG
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 99
page_end: 99
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.3 INPUTS
requirement_ids:
  - DRNG.06
  - DRNG.11
  - DRNG.12
  - DRNG.13
task_ids: []
test_ids: []
note_ids: []
aliases:
  - DRNG Implementation Evidence
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-DRNG
extraction_confidence: high
---

# I_IMP_DRNG

## Input description
I_IMP_DRNG: DRNG Implementation Evidence 282. Within this input, the vendor shall include the complete implementation artifacts of the TOE, such as source code, configuration files, and any supporting libraries or build scripts. The materials provided must represent the exact version of the DRNG deployed in the TOE, allowing for a direct inspection of its algorithmic structure, state management, entropy injection mechanisms, and cryptographic primitives. 283. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [DRNG.06], [DRNG.11], [DRNG.12], [DRNG.13] and their associated specific notes.

## Role in Source Document
This input is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.3 INPUTS. It is associated with CCN-DRNG.

## Relations
- Parent: [[CCN-DRNG]], [[CCN-EDRNG]], [[CCN-HPTRNG]], [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: [[DRNG.06]], [[DRNG.11]], [[DRNG.12]], [[DRNG.13]]
- Required by: [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]], [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]], [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]], [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]], [[CCN-DRNG]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]], [[CCN-EDRNG-ALGORITHMIC_FormalModel|CCN-EDRNG-ALGORITHMIC/FormalModel]], [[CCN-EDRNG]], [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]], [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]], [[CCN-HPTRNG]], [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]], [[CCN-NPTRNG]], [[DRNG.06]], [[DRNG.11]], [[DRNG.12]], [[DRNG.13]], [[EDRNG.06]], [[EDRNG.11]], [[EDRNG.12]], [[EDRNG.13]], [[HPTRNG.03]], [[HPTRNG.04]], [[NPTRNG.03]]
- Inputs: [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]], [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]], [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]], [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]], [[CCN-EDRNG-ALGORITHMIC_FormalModel|CCN-EDRNG-ALGORITHMIC/FormalModel]], [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]], [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]], [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]], [[DRNG.06]], [[DRNG.11]], [[DRNG.12]], [[DRNG.13]], [[EDRNG.06]], [[EDRNG.11]], [[EDRNG.12]], [[EDRNG.13]], [[HPTRNG.03]], [[HPTRNG.04]], [[NPTRNG.03]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p099_i_imp_drng_001]]

## Evidence
- Pages 99 to 99: I_IMP_DRNG: DRNG Implementation Evidence 282. Within this input, the vendor shall include the complete implementation artifacts of the TOE, such as source code, configuration files, and any supporting libraries or build scripts. The materials provided must represent the exact version of the DRNG deployed in the TOE, allowing for a direct inspection of its algorithmic structure, state management, entropy injection mechanisms, and cryptographic primitives. 283. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [DRNG.06], [DRNG.1...
- Evidence notes: [[EV_p099_i_imp_drng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p099_i_imp_drng_001]]
- `supports` -> [[DRNG.06]]
- `supports` -> [[DRNG.11]]
- `supports` -> [[DRNG.12]]
- `supports` -> [[DRNG.13]]

## Incoming edges
- [[CCN-DRNG]] -> `has_input`
- [[CCN-EDRNG]] -> `has_input`
- [[CCN-HPTRNG]] -> `has_input`
- [[CCN-NPTRNG]] -> `has_input`
- [[EV_p099_i_imp_drng_001]] -> `references`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_FormalModel|CCN-EDRNG-ALGORITHMIC/FormalModel]] -> `requires_input`
- [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]] -> `requires_input`
- [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]] -> `requires_input`
- [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]] -> `requires_input`
- [[DRNG.06]] -> `requires_input`
- [[DRNG.11]] -> `requires_input`
- [[DRNG.12]] -> `requires_input`
- [[DRNG.13]] -> `requires_input`
- [[EDRNG.06]] -> `requires_input`
- [[EDRNG.11]] -> `requires_input`
- [[EDRNG.12]] -> `requires_input`
- [[EDRNG.13]] -> `requires_input`
- [[HPTRNG.03]] -> `requires_input`
- [[HPTRNG.04]] -> `requires_input`
- [[NPTRNG.03]] -> `requires_input`
