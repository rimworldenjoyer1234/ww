---
id: evidence-concept-failure-mode-analysis
title: EV_p024_failure_mode_analysis_001
type: evidence_chunk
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
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - Failure Mode Analysis
---

# EV_p024_failure_mode_analysis_001

## Evidence text
consists of a family of probability distributions that contains the true distribution of the digital noise source output (raw random numbers). The Digital Stochastic Model integrates the Analog Stochastic Model with the Digitization Function, forming a unified mathematical description of how the physical noise source produces raw random numbers through the digitization process. Unless explicitly stated otherwise, when "stochastic model" is mentioned in this methodology, it refers to the Digital Stochastic Model. Note 12 [Digital Stochastic Model Definition] provides a formal mathematical description of the Digital stochastic Model. (Time-Local) Stationary 130. A sequence of random variables is considered to be “time-local” stationarily distributed if this sequence may be viewed as stationarily distributed at least over “short” timescales (in absolute time) that are, however, “large” compared to periods needed to generate samples for the Online Test and the tester tests. 131. This is an AIS-31 specific term. Total Failure Test 132. A mechanism designed to detect complete and typically permanent failures of the noise source during the operation of the PTRNG, ensuring that internal random numbers with effectively zero entropy are not produced. 133. This test must be capable of identifying specific failure modes of the noise source, based on a prior failure mode analysis. It shall detect any such condition as early as possible and prevent any affected output from being used. Typical implementations rely on either physical measurements (e.g., absence of expected jitter or voltage variations) or statistical tests that identify patterns indicative of a non-functioning entropy source. 134. Due to the abrupt entropy loss that characterizes total failures, they can usually be detected with high reliability and low false positive rates. The test must be tailored to the concrete behavior of the digitized output under such failure conditions, such as constant or highly repetitiv

## Role in Source Document
This evidence chunk is grounded in MEGA. It supports [[Failure_Mode_Analysis|Failure Mode Analysis]].

## Relations
- Parent: [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Failure_Mode_Analysis|Failure Mode Analysis]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Failure_Mode_Analysis|Failure Mode Analysis]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Failure_Mode_Analysis|Failure Mode Analysis]]

## Incoming edges
- [[Failure_Mode_Analysis|Failure Mode Analysis]] -> `evidenced_by`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
