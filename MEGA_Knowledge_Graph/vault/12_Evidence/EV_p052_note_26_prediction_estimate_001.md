---
id: evidence-note-26
title: EV_p052_note_26_prediction_estimate_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 52
page_end: 52
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.3 STOCHASTIC MODEL VALIDATION
  - 2.4.1.3.3 Modeled Entropy Claim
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
  - "Note 26 [Prediction Estimate]"
---

# EV_p052_note_26_prediction_estimate_001

## Evidence text
Note 26 [Prediction Estimate] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The min-entropy per raw random number bit lower bound estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , as derived from the Digital Stochastic Model, shall be validated by demonstrating that it cannot be refuted through an appropriate statistical procedure. Specifically, it shall be shown that no tailored method, applied to raw random number datasets gathered from the TOE, produce an experimental lower 𝑒𝑒𝑒𝑒𝑒𝑒 𝑒𝑒𝑒𝑒𝑒𝑒 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 entropy estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 for which ℎ𝑟𝑟𝑟𝑟𝑟𝑟 < ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . All in all, if a predictor tailored to the structure and assumptions of the stochastic model is able to predict the raw random numbers significantly 𝑒𝑒𝑒𝑒𝑒𝑒 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 better than expected (if ℎ𝑟𝑟𝑟𝑟𝑟𝑟 < ℎ𝑟𝑟𝑟𝑟𝑟𝑟 ) then, the min-entropy per raw 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 random number bit lower bound ℎ𝑟𝑟𝑟𝑟𝑟𝑟 is refuted. This indicates that the Digital Stochastic Model underestimates dependencies or overstates entropy.

- The tester shall perform the following evaluation test:

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.3 Modeled Entropy Claim. It supports [[Note_26_Prediction_Estimate|Note 26 [Prediction Estimate]]].

## Relations
- Parent: [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_26_Prediction_Estimate|Note 26 [Prediction Estimate]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_26_Prediction_Estimate|Note 26 [Prediction Estimate]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_26_Prediction_Estimate|Note 26 [Prediction Estimate]]]

## Incoming edges
- [[Note_26_Prediction_Estimate|Note 26 [Prediction Estimate]]] -> `evidenced_by`
- [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
