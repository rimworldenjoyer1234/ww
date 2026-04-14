---
id: standard-ais-31
title: AIS-31
type: standard
source_document: MEGA
source_file: mega.pdf
page_start: 24
page_end: 24
section_refs: []
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - standard
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# AIS-31

## Definition
consists of a family of probability distributions that contains the true distribution of the digital noise source output (raw random numbers). The Digital Stochastic Model integrates the Analog Stochastic Model with the Digitization Function, forming a unified mathematical description of how the physical noise source produces raw random numbers through the digitization process. Unless explicitly stated otherwise, when "stochastic model" is mentioned in this methodology, it refers to the Digital Stochastic Model. Note 12 [Digital Stochastic Model Definition] provides a formal mathematical description of the Digital stochastic Model. (Time-Local) Stationary 130. A sequence of random variables is considered to be “time-local” stationarily distributed if this sequence may be viewed as stationarily distributed at least over “short” timescales (in absolute time) that are, however, “large” compared to periods needed to generate samples for the Online Test and the tester tests. 131. This is an AIS-31 specific term. Total Failure Test 132. A mechanism designed to detect complete and typically permanent failures of the noise source during the operation of the PTRNG, ensuring that internal random numbers with effectively zero entropy are not produced. 133. This test must be capable of identifying specific failure modes of the noise source, based on a prior failure mode analysis. It shall detect any such condition as early as possible and prevent any affected output from being used. Typical implementations rely on either physical measurements (e.g., absence of expected jitter or voltage variations) or statistical tests that identify patterns indicative of a non-functioning entropy source. 134. Due to the abrupt entropy loss that characterizes total failures, they can usually be detected with high reliability and low false positive rates. The test must be tailored to the concrete behavior of the digitized output under such failure conditions, such as constant or highly repetitive sequences. Truly Random Noise Component 135. Stochastic elements of the noise source that originate from well-understood physical phenomena and exhibit inherent unpredictability. These components are responsible for the actual entropy in the output of the PTRNG and can be characterized by random variables with measurable or estimable statistical properties. 136. In contrast to global deterministic noise components, truly random noise components are uncorrelated and cannot be predicted or reproduced, even under identical operating conditions. Their behavior must be justifiable through

## Role in Source Document
This standard is grounded in MEGA.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p024_ais_31_001]]

## Evidence
- Pages 24 to 24: consists of a family of probability distributions that contains the true distribution of the digital noise source output (raw random numbers). The Digital Stochastic Model integrates the Analog Stochastic Model with the Digitization Function, forming a unified mathematical description of how the physical noise source produces raw random numbers through the digitization process. Unless explicitly stated otherwise, when "stochastic model" is mentioned in this methodology, it refers to the Digital Stochastic Model. Note 12 [Digital Stochastic Model Definition] provides a formal mathematical de...
- Evidence notes: [[EV_p024_ais_31_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p024_ais_31_001]]

## Incoming edges
- [[MEGA]] -> `aligned_with`
- [[2_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|2 PHYSICAL TRUE RANDOM NUMBER GENERATORS]] -> `references`
- [[2.1_OBJECTIVE|2.1 OBJECTIVE]] -> `references`
- [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]] -> `references`
- [[2.4.1.6_BLACK-BOX_STATISTICAL_TESTING|2.4.1.6 BLACK-BOX STATISTICAL TESTING]] -> `references`
- [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]] -> `references`
- [[3_HYBRID_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS]] -> `references`
- [[3.1_OBJECTIVE|3.1 OBJECTIVE]] -> `references`
- [[4_NON-PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS]] -> `references`
- [[4.1_OBJECTIVE|4.1 OBJECTIVE]] -> `references`
- [[7_ANNEX_A_TRACEABILITY_OF_EVALUATION_TASKS|7 ANNEX A: TRACEABILITY OF EVALUATION TASKS]] -> `references`
- [[7.1_CCN-PTRNG_EVALUATION_TASKS|7.1 CCN-PTRNG EVALUATION TASKS]] -> `references`
- [[EV_p024_ais_31_001]] -> `references`
