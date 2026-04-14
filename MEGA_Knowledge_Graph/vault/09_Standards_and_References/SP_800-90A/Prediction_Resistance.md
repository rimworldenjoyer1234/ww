---
id: sp90a-security_property-prediction-resistance
title: Prediction Resistance
type: security_property
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 12
page_end: 12
section_refs:
  - 8.8 Prediction Resistance and Backtracking Resistance
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - security_property
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Prediction Resistance

## Definition
8.8 Prediction Resistance and Backtracking Resistance

Figure 7 depicts the sequence of DRBG internal states that result from a given seed. Some subset of bits from each internal state are used to generate pseudorandom bits upon request by a user. The following discussions will use the figure to explain backtracking and prediction resistance. Suppose that a compromise occurs at Statex, where Statex contains both secret and non-secret information.

Figure 7: Sequence of DRBG States Backtracking Resistance: Backtracking resistance is provided relative to time T if there is assurance that an adversary who has knowledge of the internal state of the DRBG at some time subsequent to time T would be unable to distinguish between observations of ideal random bitstrings and (previously unseen) bitstrings that were output by the DRBG prior to time T. This assumes that the adversary is incapable of performing the work required to negate the claimed security strength of the DRBG. Backtracking resistance means that a compromise of the DRBG internal state has no effect on the security of prior outputs. That is, an adversary who is given access to all of the prior output sequence cannot distinguish it from random output with less work than is associated with the security strength of the instantiation; if the adversary knows only part of the prior output, he cannot determine any bit of that prior output sequence that he has not already seen with better than a 50-50 chance. For example, suppose that an adversary knows Statex. Backtracking resistance means that: a. The output bits from State1 to Statex-1 cannot be distinguished from random output, and b. The prior internal state values themselves (State1 to Statex-1) cannot be recovered, given knowledge of the secret information in Statex. Backtracking resistance can be provided by ensuring that the DRBG generation algorithm is a one-way function. All DRBG mechanisms in this Recommendation have been designed to provide backtracking resistance. Prediction Resistance: Prediction resistance means that a compromise of the DRBG internal state has no effect on the security of future DRBG outputs. That is, an adversary who is given access to all of the output sequence after the compromise cannot distinguish it from random output with less work than is associated with the security strength of the instantiation; if the adversary knows only part of the future output sequence, he cannot predict any bit of that future output sequence that he does not already know (with better than a 50-50 chance). For example, suppose that an adversary knows Statex. Prediction resistance means that: a. The output bits from Statex+1 and forward cannot be distinguished from an ideal random bitstring by the adversary, and b. The future internal state values themselves (Statex+1 and forward) cannot be predicted (with better than a 50-50 chance), given knowledge of Statex. Prediction resistance is provided relative to time T if there is assurance t

## Role in Source Document
This security property is grounded in SP 800-90A Rev. 1 and traced to 8.8 Prediction Resistance and Backtracking Resistance.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[09_Standards_and_References/SP_800-90A/Fresh_Entropy|Fresh Entropy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p012_prediction_resistance_001]]

## Evidence
- Pages 12 to 12: 8.8 Prediction Resistance and Backtracking Resistance Figure 7 depicts the sequence of DRBG internal states that result from a given seed. Some subset of bits from each internal state are used to generate pseudorandom bits upon request by a user. The following discussions will use the figure to explain backtracking and prediction resistance. Suppose that a compromise occurs at Statex, where Statex contains both secret and non-secret information. Figure 7: Sequence of DRBG States Backtracking Resistance: Backtracking resistance is provided relative to time T if there is assurance that an adv...
- Evidence notes: [[EV_90A_p012_prediction_resistance_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `depends_on` -> [[09_Standards_and_References/SP_800-90A/Fresh_Entropy|Fresh Entropy]]
- `described_in` -> [[8.8_Prediction_Resistance_and_Backtracking_Resistance|8.8 Prediction Resistance and Backtracking Resistance]]
- `evidenced_by` -> [[EV_90A_p012_prediction_resistance_001]]

## Incoming edges
- [[8.8_Prediction_Resistance_and_Backtracking_Resistance|8.8 Prediction Resistance and Backtracking Resistance]] -> `defines`
- [[EV_90A_p012_prediction_resistance_001]] -> `references`
- [[Forward_Secrecy|Forward Secrecy]] -> `related_to`
- [[Figure_7_Sequence_of_DRBG_States|Figure 7. Sequence of DRBG States]] -> `summarizes`
