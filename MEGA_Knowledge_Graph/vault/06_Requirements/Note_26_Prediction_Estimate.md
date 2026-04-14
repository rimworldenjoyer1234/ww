---
id: note-26
title: "Note 26 [Prediction Estimate]"
type: note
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
aliases:
  - Note 26
  - Prediction Estimate
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 26 [Prediction Estimate]

## Normative note
Note 26 [Prediction Estimate] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The min-entropy per raw random number bit lower bound estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , as derived from the Digital Stochastic Model, shall be validated by demonstrating that it cannot be refuted through an appropriate statistical procedure. Specifically, it shall be shown that no tailored method, applied to raw random number datasets gathered from the TOE, produce an experimental lower 𝑒𝑒𝑒𝑒𝑒𝑒 𝑒𝑒𝑒𝑒𝑒𝑒 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 entropy estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 for which ℎ𝑟𝑟𝑟𝑟𝑟𝑟 < ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . All in all, if a predictor tailored to the structure and assumptions of the stochastic model is able to predict the raw random numbers significantly 𝑒𝑒𝑒𝑒𝑒𝑒 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 better than expected (if ℎ𝑟𝑟𝑟𝑟𝑟𝑟 < ℎ𝑟𝑟𝑟𝑟𝑟𝑟 ) then, the min-entropy per raw 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 random number bit lower bound ℎ𝑟𝑟𝑟𝑟𝑟𝑟 is refuted. This indicates that the Digital Stochastic Model underestimates dependencies or overstates entropy.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.3 Modeled Entropy Claim.

## Relations
- Parent: [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]], [[CCN-PTRNG]], [[CCN-PTRNG-MODELVAL]], [[Table_9_Modeled_Entropy_Claim_Notes|Table 9. Modeled Entropy Claim – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p052_note_26_prediction_estimate_001]]

## Evidence
- Pages 52 to 52: Note 26 [Prediction Estimate] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The min-entropy per raw random number bit lower bound estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , as derived from the Digital Stochastic Model, shall be validated by demonstrating that it cannot be refuted through an appropriate statistical procedure. Specifically, it shall be shown that no tailored method, applied to raw random number datasets gathered from the TOE, produce an experimental lower 𝑒𝑒𝑒𝑒𝑒𝑒 𝑒𝑒𝑒𝑒𝑒𝑒 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 entropy estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 for which ℎ𝑟𝑟𝑟𝑟𝑟𝑟 < ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . All in all, if a predictor tailored to the structure and assumptions of the stochastic model is abl...
- Evidence notes: [[EV_p052_note_26_prediction_estimate_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p052_note_26_prediction_estimate_001]]
- `part_of` -> [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]]

## Incoming edges
- [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]] -> `constrained_by`
- [[PTRNG.09]] -> `constrained_by`
- [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODELVAL]] -> `has_note`
- [[Table_9_Modeled_Entropy_Claim_Notes|Table 9. Modeled Entropy Claim – Notes]] -> `has_note`
- [[EV_p052_note_26_prediction_estimate_001]] -> `references`
