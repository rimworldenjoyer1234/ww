---
id: evidence-section-2-4-1-3-1-stochastic-model-assumptions-validation
title: EV_p048_2_4_1_3_1_stochastic_model_assumptions_validation_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 48
page_end: 49
section_refs:
  - 2.4.1.3.1 Stochastic Model Assumptions Validation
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
  - 2.4.1.3.1 Stochastic Model Assumptions Validation
---

# EV_p048_2_4_1_3_1_stochastic_model_assumptions_validation_001

## Evidence text
2.4.1.3.1 Stochastic Model Assumptions Validation - The TOE shall [PTRNG.07] base the design of its noise source on a stochastic model whose underlying assumptions have been experimentally validated, and the validation process shall comply with the following notes:

Validation of Assumptions CCN Class Notes Note 19 Note 20 CCN-PTRNG Note 21 Note 22

Table 7. Validation of Assumptions – Notes

Note 20 [Pre-silicon Design Validation]

The stochastic model selected or developed for the noise source shall have been considered during its design phase. Ideally, the model should exist prior to the concrete implementation of the entropy source, serving as a design guide. Evidence shall be provided showing how the stochastic model has guided deign decisions. A stochastic model developed retrospectively for an already implemented entropy source is strongly discouraged.

Note 21 [Analog Model Assumptions]

All assumptions underlying the analog Stochastic Model shall be experimentally validated. Examples, without loss of generality, include: - Properties of the process {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 (e.g., whether the variables are iid, the process is Markovian, is stationary, is q-dependent…), - Distributional assumptions (e.g., 𝑋𝑋𝑡𝑡 ∼ 𝒟𝒟 for a known 𝒟𝒟). For this purpose, appropriate statistical hypothesis testing techniques shall be employed. Note 22 [PTG.2.1 Validation]

The (time-local) stationarity property of the {𝑅𝑅𝑖𝑖 }𝑖𝑖∈𝑁𝑁 process shall be supported by empirical results. This shall be done by analyzing autocorrelation and autocovariance computed either from the raw random numbers themselves, or from realizations of the physical variables 𝑋𝑋𝑡𝑡 – provided that the raw random numbers inherit this property from the process {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 .

- The tester shall perform the following evaluation test:

CCN-PTRNG-MODELVAL/Assumptions Inputs

Verify, using I_VAL that the assumptions considered in I_SM are consistent with the design and the implementation of the noise source, and have been experime

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.3.1 Stochastic Model Assumptions Validation. It supports [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]].

## Relations
- Parent: [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]]

## Incoming edges
- [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]] -> `evidenced_by`
- [[2.4.1.3.1_Stochastic_Model_Assumptions_Validation|2.4.1.3.1 Stochastic Model Assumptions Validation]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
