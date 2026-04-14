---
id: class-ccn-ptrng
title: CCN-PTRNG
type: functionality_class
source_document: MEGA
source_file: mega.pdf
page_start: 26
page_end: 28
section_refs:
  - 2.2 CCN-PTRNG DEFINITION
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Physical True Random Number Generator
tags:
  - mega
  - functionality_class
  - ccn-ptrng
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# CCN-PTRNG

## Definition
2.2 CCN-PTRNG DEFINITION 141. A Physical True Random Number Generator (PTRNG) is a type of True Random Number Generator that relies on dedicated hardware that has been designed to extract entropy from a physical random phenomenon. 142. A CCN-PTRNG is a PTRNG that has been successfully evaluated under the present methodology.

Figure 1. CCN-PTRNG Design Scheme 143. As indicated in Figure 1, four functional blocks—analog noise source, digitizer, post-processing, and Health Tests—are contained within the CCN-PTRNG boundary. Moreover, the analog noise source block and the digitizer together form a larger block identified as the noise source.

Noise Source 144. The Noise Source exploits an inherently unpredictable physical phenomenon to extract their stochastic behavior, generating a digitalized signal that exhibits randomness. 145. Examples of physical phenomena include thermal noise, shot noise, jitter, metastability, and radioactive decay. These may originate from dedicated hardware designs (e.g., using diodes, logic gates, or ring oscillators) or from physical experiments (e.g., measuring radioactive decay times). The dedicated hardware designs can use general-purpose components if the designer is able to understand, describe, and quantify the characteristics of the design that are relevant for the generation of random numbers. 146. The physical noise source consists of the combination of two well-defined blocks: the Analog Noise Source block and the digitizer. a) Analog Noise Source: This component produces raw random signals—analog waveforms that arise from a physical source of randomness (e.g., thermal noise, shot noise). These signals are continuous and not directly used for mathematical modeling. Instead, the analog stochastic model defines a set of physical random variables 𝑋𝑋𝑡𝑡 , to abstract and represent key properties of these signals. The variables 𝑋𝑋𝑡𝑡 do not correspond to the full signal but capture specific, physically grounded aspects of it that are essential to model its stochastic behavior (e.g., timing jitter, amplitude fluctuations). They serve as the probabilistic foundation for subsequent analysis and entropy estimation. b) Digitizer: This is the digitization mechanism component. The digitizer digitalizes the raw random signal to obtain raw random numbers, whose corresponding random variables are denoted by 𝑅𝑅𝑖𝑖 . It is important that the chosen digitalization process does not alter the statistical properties of the raw random signal, unlike a post-processing, which intentionally modifies these properties. 147. The behavior of the physical random variables shall be modeled by the Analog Stochastic Model described in Note 9 [Analog Stochastic Model Definition]. 148. The behavior of the raw random numbers must be modeled by the Digital Stochastic Model described in Note 12 [Digital Stochastic Model Definition]. The Digital Stochastic Model must cover the entire process from the origin of the randomness in the physical phenomena to the generation of the raw random numbers, with the aim of gaining complete understanding of the statistical properties of the raw random numbers. 149. Thus, the Digital Stochastic Model is defined as the composition of the Analog Stochastic Model with the digitalization function described in Note 11 [Digitization Function], together describing the entire raw random numbers generation process. 150. The Digital Stochastic Model depends on two sets of characteristic parameters that define the noise source: - The Design Parameters, denoted by {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 , consist of fixed parameters related to the specific design of the noise source (e.g., sampling rates, comparator thresholds, digitizer resolution). These parameters shall be adjustable during the design phase of the noise source and shall not be manipulable by an attacker. - The Physical Parameters, denoted by {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1, comprises physical or statistical quantities associated with the truly random components of the physical random variables and are directly linked to the underlying physical phenomena. These parameters must be measurable or estimable. Health Tests 151. Variations in parameters over time—due to aging effects, changing environmental conditions, or even minor manufacturing defects, no matter how insignificant—can cause deviations from the expected behavior of the analog noise source. Thus, Health Tests are an essential component of a CCN-PTRNG, as they are designed to detect these inadvertent failures and unintended weaknesses in the analog noise source. Three types of Health Tests are considered: Start-Up Test, Online Test, and Total Failure Test. 152. Health Tests shall be tailored to the CCN-PTRNG design. Specifically, Online Test shall be tailored to the stochastic model. This implies that these tests shall be designed to detect whether the values of the stochastic model parameters ({𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 ) lie within the set 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 , or if they have deviated from it, thus generating non-tolerable entropy defects. On the other hand, the Total Failure Test shall be supported by a detailed analysis of the noise source failure modes. Post-Processing Component 153. Once the raw random numbers are generated and tested by the Health Tests, they may be subjected to a post-processing transformation. The post-processing function applies a deterministic transformation to the raw random numbers to produce internal random numbers, thereby enhancing their statistical properties. The corresponding random variables to the internal random numbers, denoted as 𝑌𝑌𝑖𝑖 , represent the final stage of the random variables describing the entire PTRNG process.

## Role in Source Document
This functionality class is grounded in MEGA and traced to 2.2 CCN-PTRNG DEFINITION.

## Relations
- Parent: None recorded.
- Children: [[Analog_Noise_Source|Analog Noise Source]], [[Digitizer]], [[Health_Tests|Health Tests]], [[Post-Processing_Component|Post-Processing Component]], [[Figure_1_CCN-PTRNG_Design_Scheme|Figure 1. CCN-PTRNG Design Scheme]], [[I_HEALTH]], [[I_IMP]], [[I_IRN]], [[I_SM]], [[I_TDS]], [[I_TEST]], [[I_VAL]], [[Analog_Stochastic_Model|Analog Stochastic Model]], [[Digital_Stochastic_Model|Digital Stochastic Model]], [[Note_01_Functional_Design_Description|Note 1 [Functional Design Description]]], [[Note_10_Assumptions|Note 10 [Assumptions]]], [[Note_11_Digitization_Function|Note 11 [Digitization Function]]], [[Note_12_Digital_Stochastic_Model_Definition|Note 12 [Digital Stochastic Model Definition]]], [[Note_13_Auxiliary_Processes|Note 13 [Auxiliary Processes]]], [[Note_14_Avoiding_Post-Processing|Note 14 [Avoiding Post-Processing]]], [[Note_15_PTG.2.1|Note 15 [PTG.2.1]]], [[Note_16_Entropy_Bound_Formulation|Note 16 [Entropy Bound Formulation]]], [[Note_17_Entropy_Bound_Computation|Note 17 [Entropy Bound Computation]]], [[Note_18_Good_Parameters|Note 18 [Good Parameters]]], [[Note_02_Analog_Noise_Source|Note 2 [Analog Noise Source]]], [[Note_20_Pre-silicon_Design_Validation|Note 20 [Pre-silicon Design Validation]]], [[Note_21_Analog_Model_Assumptions|Note 21 [Analog Model Assumptions]]], [[Note_22_PTG.2.1_Validation|Note 22 [PTG.2.1 Validation]]], [[Note_23_Noise_Component_Separation|Note 23 [Noise Component Separation]]], [[Note_24_Estimation_Methods|Note 24 [Estimation Methods]]], [[Note_25_Real_Parameters|Note 25 [Real Parameters]]], [[Note_26_Prediction_Estimate|Note 26 [Prediction Estimate]]], [[Note_27_PTG.2.2|Note 27 [PTG.2.2]]], [[Note_28_Post-Processing_Types|Note 28 [Post-Processing Types]]], [[Note_29_Algorithmic_Post-Processing|Note 29 [Algorithmic Post-Processing]]], [[Note_03_Digitizer|Note 3 [Digitizer]]], [[Note_30_Cryptographic_Post-Processing|Note 30 [Cryptographic Post-Processing]]], [[Note_31_Tailored_to_the_Stochastic_Model|Note 31 [Tailored to the Stochastic Model]]], [[Note_32_Performance_Justification|Note 32 [Performance Justification]]], [[Note_33_Testing_Real_Parameters|Note 33 [Testing Real Parameters]]], [[Note_34_Sufficiently_Soon|Note 34 [Sufficiently Soon]]], [[Note_35_Immediate_Detection|Note 35 [Immediate Detection]]], [[Note_36_Failure_Modes|Note 36 [Failure Modes]]], [[Note_37_Implementation|Note 37 [Implementation]]], [[Note_38_Warm-Up|Note 38 [Warm-Up]]], [[Note_39_Detection_Objective|Note 39 [Detection Objective]]], [[Note_04_Post-Processing_Block|Note 4 [Post-Processing Block]]], [[Note_40_Known_Answer_Test|Note 40 [Known Answer Test]]], [[Note_41_Health_Testing_Alarms|Note 41 [Health Testing Alarms]]], [[Note_43_AIS-31_Test_Suite|Note 43 [AIS-31 Test Suite]]], [[Note_44_Evaluation_Rules|Note 44 [Evaluation Rules]]], [[Note_45_Block_Assessment|Note 45 [Block Assessment]]], [[Note_46_Restart_Assessment|Note 46 [Restart Assessment]]], [[Note_05_Health_Tests_Block|Note 5 [Health Tests Block]]], [[Note_06_Interfaces_Identification|Note 6 [Interfaces Identification]]], [[Note_07_Physical_Phenomenon|Note 7 [Physical Phenomenon]]], [[Note_08_Deterministic_Noise|Note 8 [Deterministic Noise]]], [[Note_09_Analog_Stochastic_Model_Definition|Note 9 [Analog Stochastic Model Definition]]], [[A_bad]], [[A_good]], [[A_real]], [[PTRNG.01]], [[PTRNG.02]], [[PTRNG.03]], [[PTRNG.04]], [[PTRNG.05]], [[PTRNG.06]], [[PTRNG.07]], [[PTRNG.08]], [[PTRNG.09]], [[PTRNG.10]], [[PTRNG.11]], [[PTRNG.12]], [[PTRNG.13]], [[PTRNG.14]], [[PTRNG.15]], [[PTRNG.16]], [[PTRNG.17]], [[Table_1_Evaluation_Tests_defined_for_CCN-PTRNG_Requirements|Table 1. Evaluation Tests defined for CCN-PTRNG Requirements]], [[CCN-PTRNG-BLACKBOX]], [[CCN-PTRNG-CONDITIONING]], [[CCN-PTRNG-DESIGN]], [[CCN-PTRNG-HEALTH]], [[CCN-PTRNG-MODEL]], [[CCN-PTRNG-MODELVAL]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: [[I_HEALTH]], [[I_IMP]], [[I_IRN]], [[I_SM]], [[I_TDS]], [[I_TEST]], [[I_VAL]]
- Tasks: [[CCN-PTRNG-BLACKBOX]], [[CCN-PTRNG-CONDITIONING]], [[CCN-PTRNG-DESIGN]], [[CCN-PTRNG-HEALTH]], [[CCN-PTRNG-MODELVAL]], [[CCN-PTRNG-MODEL]]
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p026_ccn_ptrng_001]]

## Evidence
- Pages 26 to 28: 2.2 CCN-PTRNG DEFINITION 141. A Physical True Random Number Generator (PTRNG) is a type of True Random Number Generator that relies on dedicated hardware that has been designed to extract entropy from a physical random phenomenon. 142. A CCN-PTRNG is a PTRNG that has been successfully evaluated under the present methodology. Figure 1. CCN-PTRNG Design Scheme 143. As indicated in Figure 1, four functional blocks—analog noise source, digitizer, post-processing, and Health Tests—are contained within the CCN-PTRNG boundary. Moreover, the analog noise source block and the digitizer together form...
- Evidence notes: [[EV_p026_ccn_ptrng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p026_ccn_ptrng_001]]
- `has_component` -> [[Analog_Noise_Source|Analog Noise Source]]
- `has_component` -> [[Digitizer]]
- `has_component` -> [[Health_Tests|Health Tests]]
- `has_component` -> [[Post-Processing_Component|Post-Processing Component]]
- `has_figure` -> [[Figure_1_CCN-PTRNG_Design_Scheme|Figure 1. CCN-PTRNG Design Scheme]]
- `has_input` -> [[I_HEALTH]]
- `has_input` -> [[I_IMP]]
- `has_input` -> [[I_IRN]]
- `has_input` -> [[I_SM]]
- `has_input` -> [[I_TDS]]
- `has_input` -> [[I_TEST]]
- `has_input` -> [[I_VAL]]
- `has_model` -> [[Analog_Stochastic_Model|Analog Stochastic Model]]
- `has_model` -> [[Digital_Stochastic_Model|Digital Stochastic Model]]
- `has_note` -> [[Note_01_Functional_Design_Description|Note 1 [Functional Design Description]]]
- `has_note` -> [[Note_10_Assumptions|Note 10 [Assumptions]]]
- `has_note` -> [[Note_11_Digitization_Function|Note 11 [Digitization Function]]]
- `has_note` -> [[Note_12_Digital_Stochastic_Model_Definition|Note 12 [Digital Stochastic Model Definition]]]
- `has_note` -> [[Note_13_Auxiliary_Processes|Note 13 [Auxiliary Processes]]]
- `has_note` -> [[Note_14_Avoiding_Post-Processing|Note 14 [Avoiding Post-Processing]]]
- `has_note` -> [[Note_15_PTG.2.1|Note 15 [PTG.2.1]]]
- `has_note` -> [[Note_16_Entropy_Bound_Formulation|Note 16 [Entropy Bound Formulation]]]
- `has_note` -> [[Note_17_Entropy_Bound_Computation|Note 17 [Entropy Bound Computation]]]
- `has_note` -> [[Note_18_Good_Parameters|Note 18 [Good Parameters]]]
- `has_note` -> [[Note_02_Analog_Noise_Source|Note 2 [Analog Noise Source]]]
- `has_note` -> [[Note_20_Pre-silicon_Design_Validation|Note 20 [Pre-silicon Design Validation]]]
- `has_note` -> [[Note_21_Analog_Model_Assumptions|Note 21 [Analog Model Assumptions]]]
- `has_note` -> [[Note_22_PTG.2.1_Validation|Note 22 [PTG.2.1 Validation]]]
- `has_note` -> [[Note_23_Noise_Component_Separation|Note 23 [Noise Component Separation]]]
- `has_note` -> [[Note_24_Estimation_Methods|Note 24 [Estimation Methods]]]
- `has_note` -> [[Note_25_Real_Parameters|Note 25 [Real Parameters]]]
- `has_note` -> [[Note_26_Prediction_Estimate|Note 26 [Prediction Estimate]]]
- `has_note` -> [[Note_27_PTG.2.2|Note 27 [PTG.2.2]]]
- `has_note` -> [[Note_28_Post-Processing_Types|Note 28 [Post-Processing Types]]]
- `has_note` -> [[Note_29_Algorithmic_Post-Processing|Note 29 [Algorithmic Post-Processing]]]
- `has_note` -> [[Note_03_Digitizer|Note 3 [Digitizer]]]
- `has_note` -> [[Note_30_Cryptographic_Post-Processing|Note 30 [Cryptographic Post-Processing]]]
- `has_note` -> [[Note_31_Tailored_to_the_Stochastic_Model|Note 31 [Tailored to the Stochastic Model]]]
- `has_note` -> [[Note_32_Performance_Justification|Note 32 [Performance Justification]]]
- `has_note` -> [[Note_33_Testing_Real_Parameters|Note 33 [Testing Real Parameters]]]
- `has_note` -> [[Note_34_Sufficiently_Soon|Note 34 [Sufficiently Soon]]]
- `has_note` -> [[Note_35_Immediate_Detection|Note 35 [Immediate Detection]]]
- `has_note` -> [[Note_36_Failure_Modes|Note 36 [Failure Modes]]]
- `has_note` -> [[Note_37_Implementation|Note 37 [Implementation]]]
- `has_note` -> [[Note_38_Warm-Up|Note 38 [Warm-Up]]]
- `has_note` -> [[Note_39_Detection_Objective|Note 39 [Detection Objective]]]
- `has_note` -> [[Note_04_Post-Processing_Block|Note 4 [Post-Processing Block]]]
- `has_note` -> [[Note_40_Known_Answer_Test|Note 40 [Known Answer Test]]]
- `has_note` -> [[Note_41_Health_Testing_Alarms|Note 41 [Health Testing Alarms]]]
- `has_note` -> [[Note_43_AIS-31_Test_Suite|Note 43 [AIS-31 Test Suite]]]
- `has_note` -> [[Note_44_Evaluation_Rules|Note 44 [Evaluation Rules]]]
- `has_note` -> [[Note_45_Block_Assessment|Note 45 [Block Assessment]]]
- `has_note` -> [[Note_46_Restart_Assessment|Note 46 [Restart Assessment]]]
- `has_note` -> [[Note_05_Health_Tests_Block|Note 5 [Health Tests Block]]]
- `has_note` -> [[Note_06_Interfaces_Identification|Note 6 [Interfaces Identification]]]
- `has_note` -> [[Note_07_Physical_Phenomenon|Note 7 [Physical Phenomenon]]]
- `has_note` -> [[Note_08_Deterministic_Noise|Note 8 [Deterministic Noise]]]
- `has_note` -> [[Note_09_Analog_Stochastic_Model_Definition|Note 9 [Analog Stochastic Model Definition]]]
- `has_parameter_set` -> [[A_bad]]
- `has_parameter_set` -> [[A_good]]
- `has_parameter_set` -> [[A_real]]
- `has_requirement` -> [[PTRNG.01]]
- `has_requirement` -> [[PTRNG.02]]
- `has_requirement` -> [[PTRNG.03]]
- `has_requirement` -> [[PTRNG.04]]
- `has_requirement` -> [[PTRNG.05]]
- `has_requirement` -> [[PTRNG.06]]
- `has_requirement` -> [[PTRNG.07]]
- `has_requirement` -> [[PTRNG.08]]
- `has_requirement` -> [[PTRNG.09]]
- `has_requirement` -> [[PTRNG.10]]
- `has_requirement` -> [[PTRNG.11]]
- `has_requirement` -> [[PTRNG.12]]
- `has_requirement` -> [[PTRNG.13]]
- `has_requirement` -> [[PTRNG.14]]
- `has_requirement` -> [[PTRNG.15]]
- `has_requirement` -> [[PTRNG.16]]
- `has_requirement` -> [[PTRNG.17]]
- `has_table` -> [[Table_1_Evaluation_Tests_defined_for_CCN-PTRNG_Requirements|Table 1. Evaluation Tests defined for CCN-PTRNG Requirements]]
- `has_task` -> [[CCN-PTRNG-BLACKBOX]]
- `has_task` -> [[CCN-PTRNG-CONDITIONING]]
- `has_task` -> [[CCN-PTRNG-DESIGN]]
- `has_task` -> [[CCN-PTRNG-HEALTH]]
- `has_task` -> [[CCN-PTRNG-MODEL]]
- `has_task` -> [[CCN-PTRNG-MODELVAL]]

## Incoming edges
- [[CCN-HPTRNG]] -> `composed_of`
- [[MEGA]] -> `has_class`
- [[EV_p026_ccn_ptrng_001]] -> `references`
- [[Figure_1_CCN-PTRNG_Design_Scheme|Figure 1. CCN-PTRNG Design Scheme]] -> `summarizes`
- [[Table_1_Evaluation_Tests_defined_for_CCN-PTRNG_Requirements|Table 1. Evaluation Tests defined for CCN-PTRNG Requirements]] -> `summarizes`
