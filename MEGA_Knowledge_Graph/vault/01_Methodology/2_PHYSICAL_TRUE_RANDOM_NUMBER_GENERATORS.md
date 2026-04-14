---
id: section-2-physical-true-random-number-generators
title: 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
type: section
source_document: MEGA
source_file: mega.pdf
page_start: 26
page_end: 65
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS

## Definition
2 PHYSICAL TRUE RANDOM NUMBER GENERATORS

2.1 OBJECTIVE 138. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-PTRNG functionality class. 139. The requirements defined in this section are based on those of the PTG.2 functionality class from AIS-31, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. The evaluation tasks have been designed so that any CCN-PTRNG successfully evaluated under this methodology can be considered PTG.2 compliant. 140. Additionally, specific requirements and evaluation procedures from [SP 800- 90B] have been incorporated. Therefore, any CCN-PTRNG successfully evaluated under this methodology greatly facilitates the compliance with [SP 800-90B] as a physical entropy source.

2.2 CCN-PTRNG DEFINITION 141. A Physical True Random Number Generator (PTRNG) is a type of True Random Number Generator that relies on dedicated hardware that has been designed to extract entropy from a physical random phenomenon. 142. A CCN-PTRNG is a PTRNG that has been successfully evaluated under the present methodology.

Figure 1. CCN-PTRNG Design Scheme 143. As indicated in Figure 1, four functional blocks—analog noise source, digitizer, post-processing, and Health Tests—are contained within the CCN-PTRNG boundary. Moreover, the analog noise source block and the digitizer together form a larger block identified as the noise source.

Noise Source 144. The Noise Source exploits an inherently unpredictable physical phenomenon to extract their stochastic behavior, generating a digitalized signal that exhibits randomness. 145. Examples of physical phenomena include thermal noise, shot noise, jitter, metastability, and radioactive decay. These may originate from dedicated hardware designs (e.g., using diodes, logic gates, or ring oscillators) or from physical experiments (e.g., measuring radioactive decay times). The dedicated hardware designs can use general-purpose components if the designer is able to understand, describe, and quantify the characteristics of the design that are relevant for the generation of random numbers. 146. The physical noise source consists of the combination of two well-defined blocks: the Analog Noise Source block and the digitizer. a) Analog Noise Source: This component produces raw random signals—analog waveforms that arise from a physical source of randomness (e.g., thermal noise, shot noise). These signals are continuous and not directly used for mathematical modeling. Instead, the analog stochastic model defines a set of physical random variables 𝑋𝑋𝑡𝑡 , to abstract and represent key properties of these signals. The variables 𝑋𝑋𝑡𝑡 do not correspond to the full signal but capture specific, physically grounded aspects of it that are essential to model its stochastic behavior (e.g., timing jitter, amplitude fluctuations). They serve as the probabilistic f

## Role in Source Document
This section is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS.

## Relations
- Parent: [[MEGA]]
- Children: [[2.1_OBJECTIVE|2.1 OBJECTIVE]], [[2.2_CCN-PTRNG_DEFINITION|2.2 CCN-PTRNG DEFINITION]], [[2.3_INPUTS|2.3 INPUTS]], [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[EV_p026_2_physical_true_random_number_generators_001]]
- Related concepts: [[AIS-31]], [[FCRNG]], [[SP_800-90B|SP 800-90B]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: [[AIS-31]], [[FCRNG]], [[SP_800-90B|SP 800-90B]]
- Evidence: [[EV_p026_2_physical_true_random_number_generators_001]]

## Evidence
- Pages 26 to 65: 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS 2.1 OBJECTIVE 138. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-PTRNG functionality class. 139. The requirements defined in this section are based on those of the PTG.2 functionality class from AIS-31, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. The evaluation tasks have been designed so that any CCN-PTRNG successfully evaluated under this methodology can be considered...
- Evidence notes: [[EV_p026_2_physical_true_random_number_generators_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[MEGA_Source_Document|mega.pdf]]
- `evidenced_by` -> [[EV_p026_2_physical_true_random_number_generators_001]]
- `has_section` -> [[2.1_OBJECTIVE|2.1 OBJECTIVE]]
- `has_section` -> [[2.2_CCN-PTRNG_DEFINITION|2.2 CCN-PTRNG DEFINITION]]
- `has_section` -> [[2.3_INPUTS|2.3 INPUTS]]
- `has_section` -> [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]]
- `includes` -> [[EV_p026_2_physical_true_random_number_generators_001]]
- `references` -> [[AIS-31]]
- `references` -> [[FCRNG]]
- `references` -> [[SP_800-90B|SP 800-90B]]

## Incoming edges
- [[MEGA]] -> `has_section`
- [[2.1_OBJECTIVE|2.1 OBJECTIVE]] -> `part_of`
- [[2.2_CCN-PTRNG_DEFINITION|2.2 CCN-PTRNG DEFINITION]] -> `part_of`
- [[2.3_INPUTS|2.3 INPUTS]] -> `part_of`
- [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]] -> `part_of`
- [[EV_p026_2_physical_true_random_number_generators_001]] -> `references`
