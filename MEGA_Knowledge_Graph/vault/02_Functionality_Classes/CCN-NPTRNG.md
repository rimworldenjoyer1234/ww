---
id: class-ccn-nptrng
title: CCN-NPTRNG
type: functionality_class
source_document: MEGA
source_file: mega.pdf
page_start: 76
page_end: 77
section_refs:
  - 4.2 CCN-NPTRNG DEFINITION
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Non-Physical True Random Number Generator
tags:
  - mega
  - functionality_class
  - ccn-nptrng
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# CCN-NPTRNG

## Definition
4.2 CCN-NPTRNG DEFINITION 225. A Non-Physical True Random Number Generator (NPTRNG) is a type of True Random Number Generator that collects entropy from non-physical noise sources, typically derived from asynchronous system events or external interactions such as user input timings, network traffic, or system-level interrupts. These sources are not intentionally designed to generate randomness but are nevertheless exploited to extract unpredictable behavior. 226. A CCN-NPTRNG is an NPTRNG that has been successfully evaluated under the present methodology. 227. As shown in Figure 3. The generic design of an NPTRNG comprises four conceptual components: two or more external non-physical noise sources, an entropy mixing function, an entropy pool with an associated entropy counter, and a post-processing component compliant with the CCN-DRNG functionality class. The non-physical noise sources lie outside the NPTRNG boundary, although they are exploited by the device on which the NPTRNG is implemented. The entropy pool may coincide with the internal state of the DRNG component, or exist as a separate component that collects and stores entropy to be periodically injected into the DRNG through reseeding. Figure 3. CCN-NPTRNG Design Scheme 228. The non-physical noise sources used by NPTRNGs are not internal components of the TOE, but rather external data sources available to the platform. While they may belong to the system hosting the NPTRNG, their behavior is not directly controlled by the designer. These sources must be individually identified and analyzed through heuristic justification, which shall demonstrate that their output is sufficiently unpredictable under the declared operational conditions. Due to their strong dependence on platform-specific configurations and external influences, the evaluation of a CCN-NPTRNG is valid only for the specified operational environment and shall not be extrapolated to others. 229. The raw random numbers collected from non-physical noise sources are combined and accumulated within an entropy pool. This process is performed through a mixing function that incorporates fresh entropy while updating the pool’s state and associated entropy counter. The entropy pool serves as the reservoir from which internal random numbers are derived, either directly—if it coincides with the internal state of the DRNG component—or indirectly—by reseeding the DRNG with the accumulated entropy at defined intervals. 230. The DRNG component shall be to the CCN-DRNG functionality class. This ensures that, once properly seeded, the DRNG component acts as a reliable security anchor, providing computationally secure internal random numbers. As in the CCN-HPTRNG functionality class, it is not sufficient to merely employ a CCN- DRNG; this component must be periodically reseeded with fresh entropy to maintain the required entropy threshold. The number of internal random numbers output by the TOE shall never exceed the amount of entropy currently tracked by the entropy counter, thus ensuring that each output bit is backed by sufficient entropy input.

## Role in Source Document
This functionality class is grounded in MEGA and traced to 4.2 CCN-NPTRNG DEFINITION.

## Relations
- Parent: None recorded.
- Children: [[Entropy_Counter|Entropy Counter]], [[Entropy_Pool|Entropy Pool]], [[Mixing_Function|Mixing Function]], [[Figure_3_CCN-NPTRNG_Design_Scheme|Figure 3. CCN-NPTRNG Design Scheme]], [[I_90A]], [[I_ENT]], [[I_ENT_NP]], [[I_HEALTH_NP]], [[I_IMP_DRNG]], [[I_IMP_NP]], [[I_TDS_NP]], [[I_TEST_NP]], [[I_VQ_DRNG]], [[Note_52_Noise_Source_Conditions|Note 52 [Noise Source Conditions]]], [[Note_53_Entropy_Counter|Note 53 [Entropy Counter]]], [[Note_54_Mixing_Entropy|Note 54 [Mixing Entropy]]], [[Note_55_NTG.1.4|Note 55 [NTG.1.4]]], [[Note_56_Fresh_Entropy|Note 56 [Fresh Entropy]]], [[Note_57_Unpredictability_Justification|Note 57 [Unpredictability Justification]]], [[Note_58_Heuristic_Estimate|Note 58 [Heuristic Estimate]]], [[Note_59_Rigor_Requirement|Note 59 [Rigor Requirement]]], [[Note_60_Entropy_Content|Note 60 [Entropy Content]]], [[Note_61_Continuous_Tests_Specifications|Note 61 [Continuous Tests Specifications]]], [[Note_62_Failure_Modes|Note 62 [Failure Modes]]], [[Note_63_Performance_Justification_-_NP|Note 63 [Performance Justification - NP]]], [[Note_64_Detection_Objective|Note 64 [Detection Objective]]], [[Note_65_Start-Up_Test_Specifications|Note 65 [Start-Up Test Specifications]]], [[Note_66_Known_Answer_Test|Note 66 [Known Answer Test]]], [[Note_67_Health_Testing_Alarms|Note 67 [Health Testing Alarms]]], [[Note_68_Block_Assessment|Note 68 [Block Assessment]]], [[Note_69_Restart_Assessment|Note 69 [Restart Assessment]]], [[NPTRNG.01]], [[NPTRNG.02]], [[NPTRNG.03]], [[NPTRNG.04]], [[NPTRNG.05]], [[NPTRNG.06]], [[NPTRNG.07]], [[NPTRNG.08]], [[NPTRNG.09]], [[Table_21_Evaluation_Tests_defined_for_CCN-NPTRNG_Requirements|Table 21. Evaluation Tests defined for CCN-NPTRNG Requirements]], [[CCN-NPTRNG-BLACKBOX]], [[CCN-NPTRNG-DESIGN]], [[CCN-NPTRNG-ENTROPY]], [[CCN-NPTRNG-HEALTH]]
- Related concepts: [[CCN-DRNG]], [[Non-Physical_Noise_Source|Non-Physical Noise Source]]
- Required by: None recorded.
- Inputs: [[I_90A]], [[I_ENT]], [[I_ENT_NP]], [[I_HEALTH_NP]], [[I_IMP_DRNG]], [[I_IMP_NP]], [[I_TDS_NP]], [[I_TEST_NP]], [[I_VQ_DRNG]]
- Tasks: [[CCN-NPTRNG-BLACKBOX]], [[CCN-NPTRNG-DESIGN]], [[CCN-NPTRNG-ENTROPY]], [[CCN-NPTRNG-HEALTH]]
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p076_ccn_nptrng_001]]

## Evidence
- Pages 76 to 77: 4.2 CCN-NPTRNG DEFINITION 225. A Non-Physical True Random Number Generator (NPTRNG) is a type of True Random Number Generator that collects entropy from non-physical noise sources, typically derived from asynchronous system events or external interactions such as user input timings, network traffic, or system-level interrupts. These sources are not intentionally designed to generate randomness but are nevertheless exploited to extract unpredictable behavior. 226. A CCN-NPTRNG is an NPTRNG that has been successfully evaluated under the present methodology. 227. As shown in Figure 3. The gene...
- Evidence notes: [[EV_p076_ccn_nptrng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p076_ccn_nptrng_001]]
- `has_component` -> [[Entropy_Counter|Entropy Counter]]
- `has_component` -> [[Entropy_Pool|Entropy Pool]]
- `has_component` -> [[Mixing_Function|Mixing Function]]
- `has_figure` -> [[Figure_3_CCN-NPTRNG_Design_Scheme|Figure 3. CCN-NPTRNG Design Scheme]]
- `has_input` -> [[I_90A]]
- `has_input` -> [[I_ENT]]
- `has_input` -> [[I_ENT_NP]]
- `has_input` -> [[I_HEALTH_NP]]
- `has_input` -> [[I_IMP_DRNG]]
- `has_input` -> [[I_IMP_NP]]
- `has_input` -> [[I_TDS_NP]]
- `has_input` -> [[I_TEST_NP]]
- `has_input` -> [[I_VQ_DRNG]]
- `has_note` -> [[Note_52_Noise_Source_Conditions|Note 52 [Noise Source Conditions]]]
- `has_note` -> [[Note_53_Entropy_Counter|Note 53 [Entropy Counter]]]
- `has_note` -> [[Note_54_Mixing_Entropy|Note 54 [Mixing Entropy]]]
- `has_note` -> [[Note_55_NTG.1.4|Note 55 [NTG.1.4]]]
- `has_note` -> [[Note_56_Fresh_Entropy|Note 56 [Fresh Entropy]]]
- `has_note` -> [[Note_57_Unpredictability_Justification|Note 57 [Unpredictability Justification]]]
- `has_note` -> [[Note_58_Heuristic_Estimate|Note 58 [Heuristic Estimate]]]
- `has_note` -> [[Note_59_Rigor_Requirement|Note 59 [Rigor Requirement]]]
- `has_note` -> [[Note_60_Entropy_Content|Note 60 [Entropy Content]]]
- `has_note` -> [[Note_61_Continuous_Tests_Specifications|Note 61 [Continuous Tests Specifications]]]
- `has_note` -> [[Note_62_Failure_Modes|Note 62 [Failure Modes]]]
- `has_note` -> [[Note_63_Performance_Justification_-_NP|Note 63 [Performance Justification - NP]]]
- `has_note` -> [[Note_64_Detection_Objective|Note 64 [Detection Objective]]]
- `has_note` -> [[Note_65_Start-Up_Test_Specifications|Note 65 [Start-Up Test Specifications]]]
- `has_note` -> [[Note_66_Known_Answer_Test|Note 66 [Known Answer Test]]]
- `has_note` -> [[Note_67_Health_Testing_Alarms|Note 67 [Health Testing Alarms]]]
- `has_note` -> [[Note_68_Block_Assessment|Note 68 [Block Assessment]]]
- `has_note` -> [[Note_69_Restart_Assessment|Note 69 [Restart Assessment]]]
- `has_requirement` -> [[NPTRNG.01]]
- `has_requirement` -> [[NPTRNG.02]]
- `has_requirement` -> [[NPTRNG.03]]
- `has_requirement` -> [[NPTRNG.04]]
- `has_requirement` -> [[NPTRNG.05]]
- `has_requirement` -> [[NPTRNG.06]]
- `has_requirement` -> [[NPTRNG.07]]
- `has_requirement` -> [[NPTRNG.08]]
- `has_requirement` -> [[NPTRNG.09]]
- `has_table` -> [[Table_21_Evaluation_Tests_defined_for_CCN-NPTRNG_Requirements|Table 21. Evaluation Tests defined for CCN-NPTRNG Requirements]]
- `has_task` -> [[CCN-NPTRNG-BLACKBOX]]
- `has_task` -> [[CCN-NPTRNG-DESIGN]]
- `has_task` -> [[CCN-NPTRNG-ENTROPY]]
- `has_task` -> [[CCN-NPTRNG-HEALTH]]
- `uses` -> [[Non-Physical_Noise_Source|Non-Physical Noise Source]]
- `uses_postprocessing` -> [[CCN-DRNG]]

## Incoming edges
- [[MEGA]] -> `has_class`
- [[EV_p076_ccn_nptrng_001]] -> `references`
- [[Figure_3_CCN-NPTRNG_Design_Scheme|Figure 3. CCN-NPTRNG Design Scheme]] -> `summarizes`
- [[Table_21_Evaluation_Tests_defined_for_CCN-NPTRNG_Requirements|Table 21. Evaluation Tests defined for CCN-NPTRNG Requirements]] -> `summarizes`
