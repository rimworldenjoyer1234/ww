---
id: evidence-sp90a-section-9-3-3-handling-prediction-resistance-requests
title: EV_90A_p044_9_3_3_handling_prediction_resistance_requests_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 44
page_end: 45
section_refs:
  - 9.3.3 Handling Prediction Resistance Requests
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
  - 9.3.3 Handling Prediction Resistance Requests
---

# EV_90A_p044_9_3_3_handling_prediction_resistance_requests_001

## Evidence text
9.3.3 Handling Prediction Resistance Requests

When pseudorandom bits are requested by a consuming application with prediction resistance, the generate function specified in Section 9.3.1 checks that the instantiation allows prediction resistance requests (see step 5 of the generate process); clears the reseed_required_flag (even though the flag won’t be used in this case); executes the substeps of generate process step 7, resulting in a reseed, a new internal state for the instantiation, and setting the additional input to a Null value; obtains pseudorandom bits (see generate process step 8); passes through generate process step 9, since another reseed will not be required; and continues with generate process step 10.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 9.3.3 Handling Prediction Resistance Requests. It supports [[9.3.3_Handling_Prediction_Resistance_Requests|9.3.3 Handling Prediction Resistance Requests]].

## Relations
- Parent: [[9.3.3_Handling_Prediction_Resistance_Requests|9.3.3 Handling Prediction Resistance Requests]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[9.3.3_Handling_Prediction_Resistance_Requests|9.3.3 Handling Prediction Resistance Requests]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[9.3.3_Handling_Prediction_Resistance_Requests|9.3.3 Handling Prediction Resistance Requests]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[9.3.3_Handling_Prediction_Resistance_Requests|9.3.3 Handling Prediction Resistance Requests]]

## Incoming edges
- [[9.3.3_Handling_Prediction_Resistance_Requests|9.3.3 Handling Prediction Resistance Requests]] -> `evidenced_by`
- [[9.3.3_Handling_Prediction_Resistance_Requests|9.3.3 Handling Prediction Resistance Requests]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
