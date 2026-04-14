---
id: class-ccn-hptrng
title: CCN-HPTRNG
type: functionality_class
source_document: MEGA
source_file: mega.pdf
page_start: 66
page_end: 67
section_refs:
  - 3.2 CCN-HPTRNG DEFINITION
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Hybrid Physical True Random Number Generator
tags:
  - mega
  - functionality_class
  - ccn-hptrng
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# CCN-HPTRNG

## Definition
3.2 CCN-HPTRNG DEFINITION 204. A Hybrid Physical True Random Number Generator (HPTRNG) is a type of Physical True Random Number Generator (PTRNG) that includes cryptographic post-processing with memory, based on a DRNG. 205. A CCN-HPTRNG is a HPTRNG that has been successfully evaluated under the present methodology. 206. The general structure of the CCN-HPTRNG is shown in Figure 2. It indicates that a CCN-HPTRNG consists of the combination of an inner PTRNG and a DRNG post- processing component, both of which must comply with the CCN-PTRNG and CCN-DRNG functionality classes, respectively. Consequently, the evaluation of a CCN-HPTRNG necessarily involves the evaluation of both a CCN-PTRNG and a CCN-DRNG.

Figure 2. CCN-HPTRNG Design Scheme 207. The goal of this functionality class is to ensure computational security in addition to the information-theoretical security provided by its physical noise source (as in CCN-PTRNG). This is achieved through the following requirements: - Using a stateful cryptographic post-processing component compliant to CCN-DRNG class, as opposed to the (optional) simple algorithmic post- processing used in CCN-PTRNG functionality class. The DRNG post- processing component may be viewed as an additional security anchor for a situation where the entropy from the noise source per output bit is smaller than assumed. - Data compression to increase entropy per bit. The CCN-HPTRNG class requires that 𝑐𝑐𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 > 1. Unlike in CCN-EDRNG, the cryptographic post- processing in CCN-HPTRNG cannot extend its input data, its role is strictly to enhance the quality of the already present entropy.

## Role in Source Document
This functionality class is grounded in MEGA and traced to 3.2 CCN-HPTRNG DEFINITION.

## Relations
- Parent: None recorded.
- Children: [[CCN-DRNG]], [[CCN-PTRNG]], [[Figure_2_CCN-HPTRNG_Design_Scheme|Figure 2. CCN-HPTRNG Design Scheme]], [[I_90A]], [[I_HEALTH]], [[I_HPTRNG]], [[I_IMP]], [[I_IMP_DRNG]], [[I_IRN]], [[I_SM]], [[I_TDS]], [[I_TEST]], [[I_VAL]], [[I_VQ_DRNG]], [[Note_47_Integration_Evidence|Note 47 [Integration Evidence]]], [[Note_48_Inner_PTRNG_Health|Note 48 [Inner PTRNG Health]]], [[Note_49_Compression_Rate|Note 49 [Compression Rate]]], [[Note_50_Reseeding_Option|Note 50 [Reseeding Option]]], [[Note_51_Entropy_Injection_Justification|Note 51 [Entropy Injection Justification]]], [[HPTRNG.01]], [[HPTRNG.02]], [[HPTRNG.03]], [[HPTRNG.04]], [[Table_17_Evaluation_Tests_defined_for_CCN-HPTRNG_Requirements|Table 17. Evaluation Tests defined for CCN-HPTRNG Requirements]], [[CCN-HPTRNG-DESIGN]], [[CCN-HPTRNG-POSTPROCESSING]], [[CCN-HPTRNG-SOURCE]]
- Related concepts: [[Intermediate_Random_Numbers|Intermediate Random Numbers]]
- Required by: None recorded.
- Inputs: [[I_90A]], [[I_HEALTH]], [[I_HPTRNG]], [[I_IMP]], [[I_IMP_DRNG]], [[I_IRN]], [[I_SM]], [[I_TDS]], [[I_TEST]], [[I_VAL]], [[I_VQ_DRNG]]
- Tasks: [[CCN-HPTRNG-DESIGN]], [[CCN-HPTRNG-POSTPROCESSING]], [[CCN-HPTRNG-SOURCE]]
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p066_ccn_hptrng_001]]

## Evidence
- Pages 66 to 67: 3.2 CCN-HPTRNG DEFINITION 204. A Hybrid Physical True Random Number Generator (HPTRNG) is a type of Physical True Random Number Generator (PTRNG) that includes cryptographic post-processing with memory, based on a DRNG. 205. A CCN-HPTRNG is a HPTRNG that has been successfully evaluated under the present methodology. 206. The general structure of the CCN-HPTRNG is shown in Figure 2. It indicates that a CCN-HPTRNG consists of the combination of an inner PTRNG and a DRNG post- processing component, both of which must comply with the CCN-PTRNG and CCN-DRNG functionality classes, respectively. C...
- Evidence notes: [[EV_p066_ccn_hptrng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `composed_of` -> [[CCN-DRNG]]
- `composed_of` -> [[CCN-PTRNG]]
- `evidenced_by` -> [[EV_p066_ccn_hptrng_001]]
- `has_figure` -> [[Figure_2_CCN-HPTRNG_Design_Scheme|Figure 2. CCN-HPTRNG Design Scheme]]
- `has_input` -> [[I_90A]]
- `has_input` -> [[I_HEALTH]]
- `has_input` -> [[I_HPTRNG]]
- `has_input` -> [[I_IMP]]
- `has_input` -> [[I_IMP_DRNG]]
- `has_input` -> [[I_IRN]]
- `has_input` -> [[I_SM]]
- `has_input` -> [[I_TDS]]
- `has_input` -> [[I_TEST]]
- `has_input` -> [[I_VAL]]
- `has_input` -> [[I_VQ_DRNG]]
- `has_note` -> [[Note_47_Integration_Evidence|Note 47 [Integration Evidence]]]
- `has_note` -> [[Note_48_Inner_PTRNG_Health|Note 48 [Inner PTRNG Health]]]
- `has_note` -> [[Note_49_Compression_Rate|Note 49 [Compression Rate]]]
- `has_note` -> [[Note_50_Reseeding_Option|Note 50 [Reseeding Option]]]
- `has_note` -> [[Note_51_Entropy_Injection_Justification|Note 51 [Entropy Injection Justification]]]
- `has_requirement` -> [[HPTRNG.01]]
- `has_requirement` -> [[HPTRNG.02]]
- `has_requirement` -> [[HPTRNG.03]]
- `has_requirement` -> [[HPTRNG.04]]
- `has_table` -> [[Table_17_Evaluation_Tests_defined_for_CCN-HPTRNG_Requirements|Table 17. Evaluation Tests defined for CCN-HPTRNG Requirements]]
- `has_task` -> [[CCN-HPTRNG-DESIGN]]
- `has_task` -> [[CCN-HPTRNG-POSTPROCESSING]]
- `has_task` -> [[CCN-HPTRNG-SOURCE]]
- `uses` -> [[Intermediate_Random_Numbers|Intermediate Random Numbers]]

## Incoming edges
- [[Compression_Rate|Compression Rate]] -> `constrains`
- [[MEGA]] -> `has_class`
- [[EV_p066_ccn_hptrng_001]] -> `references`
- [[Figure_2_CCN-HPTRNG_Design_Scheme|Figure 2. CCN-HPTRNG Design Scheme]] -> `summarizes`
- [[Table_17_Evaluation_Tests_defined_for_CCN-HPTRNG_Requirements|Table 17. Evaluation Tests defined for CCN-HPTRNG Requirements]] -> `summarizes`
