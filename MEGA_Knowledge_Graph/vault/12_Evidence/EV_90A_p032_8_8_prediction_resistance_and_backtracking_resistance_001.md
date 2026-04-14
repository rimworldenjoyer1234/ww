---
id: evidence-sp90a-section-8-8-prediction-resistance-and-backtracking-resistance
title: EV_90A_p032_8_8_prediction_resistance_and_backtracking_resistance_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 32
page_end: 35
section_refs:
  - 8.8 Prediction Resistance and Backtracking Resistance
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 8.8 Prediction Resistance and Backtracking Resistance
---

# EV_90A_p032_8_8_prediction_resistance_and_backtracking_resistance_001

## Evidence text
8.8 Prediction Resistance and Backtracking Resistance

Figure 7 depicts the sequence of DRBG internal states that result from a given seed. Some subset of bits from each internal state are used to generate pseudorandom bits upon request by a user. The following discussions will use the figure to explain backtracking and prediction resistance. Suppose that a compromise occurs at Statex, where Statex contains both secret and non-secret information.

Figure 7: Sequence of DRBG States Backtracking Resistance: Backtracking resistance is provided relative to time T if there is assurance that an adversary who has knowledge of the internal state of the DRBG at some time subsequent to time T would be unable to distinguish between observations of ideal random bitstrings and (previously unseen) bitstrings that were output by the DRBG prior to time T. This assumes that the adversary is incapable of performing the work required to negate the claimed security strength of the DRBG. Backtracking resistance means that a compromise of the DRBG internal state has no effect on the security of prior outputs. That is, an adversary who is given access to all of the prior output sequence cannot distinguish it from random output with less work than is associated with the security strength of the instantiation; if the adversary knows only part of the prior output, he cannot determine any bit of that prior output sequence that he has not already seen with better than a 50-50 chance. For example, suppose that an adversary knows Statex. Backtracking resistance means that: a. The output bits from State1 to Statex-1 cannot be distinguished from random output, and b. The prior internal state values themselves (State1 to Statex-1) cannot be recovered, given knowledge of the secret information in Statex. Backtracking resistance can be provided by ensuring that the DRBG generation algorithm is a one-way function. All DRBG mechanisms in this Recommendation have been designed to provide backtracking re

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 8.8 Prediction Resistance and Backtracking Resistance. It supports [[8.8_Prediction_Resistance_and_Backtracking_Resistance|8.8 Prediction Resistance and Backtracking Resistance]].

## Relations
- Parent: [[8.8_Prediction_Resistance_and_Backtracking_Resistance|8.8 Prediction Resistance and Backtracking Resistance]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[8.8_Prediction_Resistance_and_Backtracking_Resistance|8.8 Prediction Resistance and Backtracking Resistance]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[8.8_Prediction_Resistance_and_Backtracking_Resistance|8.8 Prediction Resistance and Backtracking Resistance]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[8.8_Prediction_Resistance_and_Backtracking_Resistance|8.8 Prediction Resistance and Backtracking Resistance]]

## Incoming edges
- [[8.8_Prediction_Resistance_and_Backtracking_Resistance|8.8 Prediction Resistance and Backtracking Resistance]] -> `evidenced_by`
- [[8.8_Prediction_Resistance_and_Backtracking_Resistance|8.8 Prediction Resistance and Backtracking Resistance]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
