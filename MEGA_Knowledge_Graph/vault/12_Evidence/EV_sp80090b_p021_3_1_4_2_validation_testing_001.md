---
id: evidence-sp90b-section-3-1-4-2-validation-testing
title: EV_sp80090b_p021_3_1_4_2_validation_testing_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 21
page_end: 21
section_refs:
  - 3.1.4.2 Validation Testing
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 3.1.4.2 Validation Testing
---

# EV_sp80090b_p021_3_1_4_2_validation_testing_001

## Evidence text
3.1.4.2 Validation Testing

The restart tests check the relations between noise source samples generated after restarting the entropy source, and compare the results to the initial entropy estimate, HI (see Section 3.1.3).

First, the sanity check described in Section 3.1.4.3 is performed on the matrix M. If the test fails, the validation fails and no entropy estimate is awarded. If the noise source does not fail the sanity check, then the entropy estimation methods described in Section 6.1 (for the IID track) or Section 6.2 (for the non-IID track) are performed on the row and the column datasets, based on the track of the entropy source. Let Hr and Hc be the resulting entropy estimates of the row and the column datasets, respectively. The entropy estimates from the row and the column datasets are expected to be close to the initial entropy estimate HI. If the minimum of Hr and Hc is less than half of HI, the validation fails, and no entropy estimate is awarded. Otherwise, the entropy assessment of the noise source is taken as the minimum of the row, the column and the initial estimates, i.e., min(Hr, Hc, HI). If the noise source does not fail the restart tests, and the entropy source does not include a conditioning component, the entropy source will be validated at H=min(Hr, Hc, HI). If the entropy source includes a conditioning component, the entropy assessment of the entropy source is updated as described in Section 3.1.5.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1.4.2 Validation Testing. It supports [[SP800-90B_3.1.4.2_Validation_Testing|3.1.4.2 Validation Testing]].

## Relations
- Parent: [[SP800-90B_3.1.4.2_Validation_Testing|3.1.4.2 Validation Testing]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.4.2_Validation_Testing|3.1.4.2 Validation Testing]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1.4.2_Validation_Testing|3.1.4.2 Validation Testing]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1.4.2_Validation_Testing|3.1.4.2 Validation Testing]]

## Incoming edges
- [[SP800-90B_3.1.4.2_Validation_Testing|3.1.4.2 Validation Testing]] -> `evidenced_by`
- [[SP800-90B_3.1.4.2_Validation_Testing|3.1.4.2 Validation Testing]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
