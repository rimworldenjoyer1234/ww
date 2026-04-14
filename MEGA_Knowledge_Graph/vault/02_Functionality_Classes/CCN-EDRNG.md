---
id: class-ccn-edrng
title: CCN-EDRNG
type: functionality_class
source_document: MEGA
source_file: mega.pdf
page_start: 116
page_end: 117
section_refs:
  - 6.2 CCN-EDRNG DEFINITION
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Enhanced Deterministic Random Number Generator
tags:
  - mega
  - functionality_class
  - ccn-edrng
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# CCN-EDRNG

## Definition
6.2 CCN-EDRNG DEFINITION 305. Enhanced Deterministic Random Number Generators, denoted by EDRNG, are a type of RNG that generates random numbers through deterministic algorithms supported by the injection of fresh entropy. 306. A EDRNG is claimed to belong to the CCN-EDRNG functionality class if has been successfully evaluated under the present methodology. CCN-EDRNG is a CCN class that extends the security requirements of CCN-DRNG class by adding the enhanced forward secrecy capability. 307. The general structure of the CCN-EDRNG is shown in Figure 5.

Figure 5. CCN-EDRNG Design Scheme 308. For a DRNG to comply with CCN-EDRNG functionality class: - The DRNG must be capable of performing at least one of the following: triggering a reseeding procedure or accepting high-entropy additional input— provided by at least 240 bits of min-entropy—through its state transition function. - Any fresh entropy—i.e., the seed material used in the reseeding process and the high-entropy additional input—inserted into the DRNG must be provided by a validated CCN-PTRNG.

## Role in Source Document
This functionality class is grounded in MEGA and traced to 6.2 CCN-EDRNG DEFINITION.

## Relations
- Parent: None recorded.
- Children: [[Figure_5_CCN-EDRNG_Design_Scheme|Figure 5. CCN-EDRNG Design Scheme]], [[I_90A]], [[I_IMP_DRNG]], [[I_VQ_DRNG]], [[Note_88_DRG.4.10|Note 88 [DRG.4.10]]], [[03_Concepts/Security_Strength|Security Strength]], [[EDRNG.01]], [[EDRNG.02]], [[EDRNG.03]], [[EDRNG.04]], [[EDRNG.05]], [[EDRNG.06]], [[EDRNG.07]], [[EDRNG.08]], [[EDRNG.09]], [[EDRNG.10]], [[EDRNG.11]], [[EDRNG.12]], [[EDRNG.13]], [[EDRNG.14]], [[EDRNG.15]], [[EDRNG.16]], [[Table_43_Evaluation_Tests_defined_for_CCN-EDRNG_Requirements|Table 43. Evaluation Tests defined for CCN-EDRNG Requirements]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG-ENTROPY]], [[CCN-EDRNG-IMPLEMENTATION]]
- Related concepts: [[DRBG]], [[Enhanced_Backward_Secrecy|Enhanced Backward Secrecy]], [[Enhanced_Forward_Secrecy|Enhanced Forward Secrecy]]
- Required by: None recorded.
- Inputs: [[I_90A]], [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG-ENTROPY]], [[CCN-EDRNG-IMPLEMENTATION]]
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p116_ccn_edrng_001]]

## Evidence
- Pages 116 to 117: 6.2 CCN-EDRNG DEFINITION 305. Enhanced Deterministic Random Number Generators, denoted by EDRNG, are a type of RNG that generates random numbers through deterministic algorithms supported by the injection of fresh entropy. 306. A EDRNG is claimed to belong to the CCN-EDRNG functionality class if has been successfully evaluated under the present methodology. CCN-EDRNG is a CCN class that extends the security requirements of CCN-DRNG class by adding the enhanced forward secrecy capability. 307. The general structure of the CCN-EDRNG is shown in Figure 5. Figure 5. CCN-EDRNG Design Scheme 308....
- Evidence notes: [[EV_p116_ccn_edrng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p116_ccn_edrng_001]]
- `has_figure` -> [[Figure_5_CCN-EDRNG_Design_Scheme|Figure 5. CCN-EDRNG Design Scheme]]
- `has_input` -> [[I_90A]]
- `has_input` -> [[I_IMP_DRNG]]
- `has_input` -> [[I_VQ_DRNG]]
- `has_note` -> [[Note_88_DRG.4.10|Note 88 [DRG.4.10]]]
- `has_property` -> [[03_Concepts/Security_Strength|Security Strength]]
- `has_requirement` -> [[EDRNG.01]]
- `has_requirement` -> [[EDRNG.02]]
- `has_requirement` -> [[EDRNG.03]]
- `has_requirement` -> [[EDRNG.04]]
- `has_requirement` -> [[EDRNG.05]]
- `has_requirement` -> [[EDRNG.06]]
- `has_requirement` -> [[EDRNG.07]]
- `has_requirement` -> [[EDRNG.08]]
- `has_requirement` -> [[EDRNG.09]]
- `has_requirement` -> [[EDRNG.10]]
- `has_requirement` -> [[EDRNG.11]]
- `has_requirement` -> [[EDRNG.12]]
- `has_requirement` -> [[EDRNG.13]]
- `has_requirement` -> [[EDRNG.14]]
- `has_requirement` -> [[EDRNG.15]]
- `has_requirement` -> [[EDRNG.16]]
- `has_table` -> [[Table_43_Evaluation_Tests_defined_for_CCN-EDRNG_Requirements|Table 43. Evaluation Tests defined for CCN-EDRNG Requirements]]
- `has_task` -> [[CCN-EDRNG-ALGORITHMIC]]
- `has_task` -> [[CCN-EDRNG-ENTROPY]]
- `has_task` -> [[CCN-EDRNG-IMPLEMENTATION]]
- `related_to` -> [[DRBG]]
- `related_to` -> [[Enhanced_Backward_Secrecy|Enhanced Backward Secrecy]]
- `related_to` -> [[Enhanced_Forward_Secrecy|Enhanced Forward Secrecy]]

## Incoming edges
- [[MEGA]] -> `has_class`
- [[EV_p116_ccn_edrng_001]] -> `references`
- [[High-Entropy_Additional_Input|High-Entropy Additional Input]] -> `related_to`
- [[Figure_5_CCN-EDRNG_Design_Scheme|Figure 5. CCN-EDRNG Design Scheme]] -> `summarizes`
- [[Table_43_Evaluation_Tests_defined_for_CCN-EDRNG_Requirements|Table 43. Evaluation Tests defined for CCN-EDRNG Requirements]] -> `summarizes`
