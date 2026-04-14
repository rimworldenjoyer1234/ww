---
id: input-i-vq-drng
title: I_VQ_DRNG
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 98
page_end: 99
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.3 INPUTS
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - DRNG Vendor Questionnaire
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-DRNG
extraction_confidence: high
---

# I_VQ_DRNG

## Input description
I_VQ_DRNG: DRNG Vendor Questionnaire 277. The vendor shall provide this input in case the DRNG is based on a generic scheme not compliant with the standardized Hash_DRBG or HMAC_DRBG constructions from [SP 800-90A] 278. This input consists of a Vendor Questionnaire (VQ), which contains the vendor’s answers to a structured set of questions provided by the laboratory. These questions are designed to extract all relevant information required to evaluate generic DRNG designs, with a focus on the formal justification of the AIS-20 security properties from [FCRNG]. 279. All in all, this input contains all the evidence related to the DRNG’s algorithmic design, formal model, entropy acquisition, seeding and reseeding procedures, and security properties.

## Role in Source Document
This input is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.3 INPUTS. It is associated with CCN-DRNG.

## Relations
- Parent: [[CCN-DRNG]], [[CCN-EDRNG]], [[CCN-HPTRNG]], [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[CCN-DRNG-ALGORITHMIC_DRG.3.10|CCN-DRNG-ALGORITHMIC/DRG.3.10]], [[CCN-DRNG-ALGORITHMIC_DRG.3.2|CCN-DRNG-ALGORITHMIC/DRG.3.2]], [[CCN-DRNG-ALGORITHMIC_DRG.3.3|CCN-DRNG-ALGORITHMIC/DRG.3.3]], [[CCN-DRNG-ALGORITHMIC_DRG.3.5|CCN-DRNG-ALGORITHMIC/DRG.3.5]], [[CCN-DRNG-ALGORITHMIC_DRG.3.6|CCN-DRNG-ALGORITHMIC/DRG.3.6]], [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]], [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]], [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]], [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]], [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]], [[CCN-DRNG-ENTROPY_Reseeding|CCN-DRNG-ENTROPY/Reseeding]], [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]], [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]], [[CCN-DRNG-IMPLEMENTATION_MEMeC|CCN-DRNG-IMPLEMENTATION/MEMeC]], [[CCN-DRNG]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.10|CCN-EDRNG-ALGORITHMIC/DRG.3.10]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.2|CCN-EDRNG-ALGORITHMIC/DRG.3.2]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.3|CCN-EDRNG-ALGORITHMIC/DRG.3.3]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.5|CCN-EDRNG-ALGORITHMIC/DRG.3.5]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.6|CCN-EDRNG-ALGORITHMIC/DRG.3.6]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]], [[CCN-EDRNG-ALGORITHMIC_DRG.4.10|CCN-EDRNG-ALGORITHMIC/DRG.4.10]], [[CCN-EDRNG-ALGORITHMIC_FormalModel|CCN-EDRNG-ALGORITHMIC/FormalModel]], [[CCN-EDRNG-ALGORITHMIC_Security_Strength|CCN-EDRNG-ALGORITHMIC/Security Strength]], [[CCN-EDRNG-ENTROPY_Reseeding|CCN-EDRNG-ENTROPY/Reseeding]], [[CCN-EDRNG-ENTROPY_Seeding|CCN-EDRNG-ENTROPY/Seeding]], [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]], [[CCN-EDRNG-IMPLEMENTATION_MEMeC|CCN-EDRNG-IMPLEMENTATION/MEMeC]], [[CCN-EDRNG]], [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]], [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]], [[CCN-HPTRNG]], [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]], [[CCN-NPTRNG]], [[DRNG.01]], [[DRNG.02]], [[DRNG.03]], [[DRNG.04]], [[DRNG.06]], [[DRNG.07]], [[DRNG.08]], [[DRNG.09]], [[DRNG.10]], [[DRNG.11]], [[DRNG.12]], [[DRNG.13]], [[DRNG.14]], [[DRNG.15]], [[EDRNG.01]], [[EDRNG.02]], [[EDRNG.03]], [[EDRNG.04]], [[EDRNG.06]], [[EDRNG.07]], [[EDRNG.08]], [[EDRNG.09]], [[EDRNG.10]], [[EDRNG.11]], [[EDRNG.12]], [[EDRNG.13]], [[EDRNG.14]], [[EDRNG.15]], [[EDRNG.16]], [[HPTRNG.03]], [[HPTRNG.04]], [[NPTRNG.03]]
- Inputs: [[CCN-DRNG-ALGORITHMIC_DRG.3.10|CCN-DRNG-ALGORITHMIC/DRG.3.10]], [[CCN-DRNG-ALGORITHMIC_DRG.3.2|CCN-DRNG-ALGORITHMIC/DRG.3.2]], [[CCN-DRNG-ALGORITHMIC_DRG.3.3|CCN-DRNG-ALGORITHMIC/DRG.3.3]], [[CCN-DRNG-ALGORITHMIC_DRG.3.5|CCN-DRNG-ALGORITHMIC/DRG.3.5]], [[CCN-DRNG-ALGORITHMIC_DRG.3.6|CCN-DRNG-ALGORITHMIC/DRG.3.6]], [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]], [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]], [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]], [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]], [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]], [[CCN-DRNG-ENTROPY_Reseeding|CCN-DRNG-ENTROPY/Reseeding]], [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]], [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]], [[CCN-DRNG-IMPLEMENTATION_MEMeC|CCN-DRNG-IMPLEMENTATION/MEMeC]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.10|CCN-EDRNG-ALGORITHMIC/DRG.3.10]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.2|CCN-EDRNG-ALGORITHMIC/DRG.3.2]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.3|CCN-EDRNG-ALGORITHMIC/DRG.3.3]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.5|CCN-EDRNG-ALGORITHMIC/DRG.3.5]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.6|CCN-EDRNG-ALGORITHMIC/DRG.3.6]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]], [[CCN-EDRNG-ALGORITHMIC_DRG.4.10|CCN-EDRNG-ALGORITHMIC/DRG.4.10]], [[CCN-EDRNG-ALGORITHMIC_FormalModel|CCN-EDRNG-ALGORITHMIC/FormalModel]], [[CCN-EDRNG-ALGORITHMIC_Security_Strength|CCN-EDRNG-ALGORITHMIC/Security Strength]], [[CCN-EDRNG-ENTROPY_Reseeding|CCN-EDRNG-ENTROPY/Reseeding]], [[CCN-EDRNG-ENTROPY_Seeding|CCN-EDRNG-ENTROPY/Seeding]], [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]], [[CCN-EDRNG-IMPLEMENTATION_MEMeC|CCN-EDRNG-IMPLEMENTATION/MEMeC]], [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]], [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]], [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]], [[DRNG.01]], [[DRNG.02]], [[DRNG.03]], [[DRNG.04]], [[DRNG.06]], [[DRNG.07]], [[DRNG.08]], [[DRNG.09]], [[DRNG.10]], [[DRNG.11]], [[DRNG.12]], [[DRNG.13]], [[DRNG.14]], [[DRNG.15]], [[EDRNG.01]], [[EDRNG.02]], [[EDRNG.03]], [[EDRNG.04]], [[EDRNG.06]], [[EDRNG.07]], [[EDRNG.08]], [[EDRNG.09]], [[EDRNG.10]], [[EDRNG.11]], [[EDRNG.12]], [[EDRNG.13]], [[EDRNG.14]], [[EDRNG.15]], [[EDRNG.16]], [[HPTRNG.03]], [[HPTRNG.04]], [[NPTRNG.03]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p098_i_vq_drng_001]]

## Evidence
- Pages 98 to 99: I_VQ_DRNG: DRNG Vendor Questionnaire 277. The vendor shall provide this input in case the DRNG is based on a generic scheme not compliant with the standardized Hash_DRBG or HMAC_DRBG constructions from [SP 800-90A] 278. This input consists of a Vendor Questionnaire (VQ), which contains the vendor’s answers to a structured set of questions provided by the laboratory. These questions are designed to extract all relevant information required to evaluate generic DRNG designs, with a focus on the formal justification of the AIS-20 security properties from [FCRNG]. 279. All in all, this input con...
- Evidence notes: [[EV_p098_i_vq_drng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p098_i_vq_drng_001]]

## Incoming edges
- [[CCN-DRNG]] -> `has_input`
- [[CCN-EDRNG]] -> `has_input`
- [[CCN-HPTRNG]] -> `has_input`
- [[CCN-NPTRNG]] -> `has_input`
- [[EV_p098_i_vq_drng_001]] -> `references`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.10|CCN-DRNG-ALGORITHMIC/DRG.3.10]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.2|CCN-DRNG-ALGORITHMIC/DRG.3.2]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.3|CCN-DRNG-ALGORITHMIC/DRG.3.3]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.5|CCN-DRNG-ALGORITHMIC/DRG.3.5]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.6|CCN-DRNG-ALGORITHMIC/DRG.3.6]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]] -> `requires_input`
- [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]] -> `requires_input`
- [[CCN-DRNG-ENTROPY_Reseeding|CCN-DRNG-ENTROPY/Reseeding]] -> `requires_input`
- [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]] -> `requires_input`
- [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]] -> `requires_input`
- [[CCN-DRNG-IMPLEMENTATION_MEMeC|CCN-DRNG-IMPLEMENTATION/MEMeC]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.10|CCN-EDRNG-ALGORITHMIC/DRG.3.10]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.2|CCN-EDRNG-ALGORITHMIC/DRG.3.2]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.3|CCN-EDRNG-ALGORITHMIC/DRG.3.3]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.5|CCN-EDRNG-ALGORITHMIC/DRG.3.5]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.6|CCN-EDRNG-ALGORITHMIC/DRG.3.6]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_DRG.4.10|CCN-EDRNG-ALGORITHMIC/DRG.4.10]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_FormalModel|CCN-EDRNG-ALGORITHMIC/FormalModel]] -> `requires_input`
- [[CCN-EDRNG-ALGORITHMIC_Security_Strength|CCN-EDRNG-ALGORITHMIC/Security Strength]] -> `requires_input`
- [[CCN-EDRNG-ENTROPY_Reseeding|CCN-EDRNG-ENTROPY/Reseeding]] -> `requires_input`
- [[CCN-EDRNG-ENTROPY_Seeding|CCN-EDRNG-ENTROPY/Seeding]] -> `requires_input`
- [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]] -> `requires_input`
- [[CCN-EDRNG-IMPLEMENTATION_MEMeC|CCN-EDRNG-IMPLEMENTATION/MEMeC]] -> `requires_input`
- [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]] -> `requires_input`
- [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]] -> `requires_input`
- [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]] -> `requires_input`
- [[DRNG.01]] -> `requires_input`
- [[DRNG.02]] -> `requires_input`
- [[DRNG.03]] -> `requires_input`
- [[DRNG.04]] -> `requires_input`
- [[DRNG.06]] -> `requires_input`
- [[DRNG.07]] -> `requires_input`
- [[DRNG.08]] -> `requires_input`
- [[DRNG.09]] -> `requires_input`
- [[DRNG.10]] -> `requires_input`
- [[DRNG.11]] -> `requires_input`
- [[DRNG.12]] -> `requires_input`
- [[DRNG.13]] -> `requires_input`
- [[DRNG.14]] -> `requires_input`
- [[DRNG.15]] -> `requires_input`
- [[EDRNG.01]] -> `requires_input`
- [[EDRNG.02]] -> `requires_input`
- [[EDRNG.03]] -> `requires_input`
- [[EDRNG.04]] -> `requires_input`
- [[EDRNG.06]] -> `requires_input`
- [[EDRNG.07]] -> `requires_input`
- [[EDRNG.08]] -> `requires_input`
- [[EDRNG.09]] -> `requires_input`
- [[EDRNG.10]] -> `requires_input`
- [[EDRNG.11]] -> `requires_input`
- [[EDRNG.12]] -> `requires_input`
- [[EDRNG.13]] -> `requires_input`
- [[EDRNG.14]] -> `requires_input`
- [[EDRNG.15]] -> `requires_input`
- [[EDRNG.16]] -> `requires_input`
- [[HPTRNG.03]] -> `requires_input`
- [[HPTRNG.04]] -> `requires_input`
- [[NPTRNG.03]] -> `requires_input`
