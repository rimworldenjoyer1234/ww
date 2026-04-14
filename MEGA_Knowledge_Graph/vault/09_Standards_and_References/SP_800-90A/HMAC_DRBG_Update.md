---
id: sp90a-function-hmac-drbg-update
title: HMAC_DRBG_Update
type: function
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 8
page_end: 8
section_refs:
  - 10.1.2.2 The HMAC_DRBG Update Function (Update)
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - function
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# HMAC_DRBG_Update

## Definition
List of Figures Figure 1: DRBG Functional Model............................................................................................................11 Figure 2: DRBG Instantiation....................................................................................................................13 Figure 3: DRBG Mechanism Functions within a Single Device.............................................................16 Figure 4: Distributed DRBG Mechanism Functions ...............................................................................17 Figure 5: Seed Construction for Instantiation.........................................................................................18 Figure 6: Seed Construction for Reseeding............................................................................................18 Figure 7: Sequence of DRBG States ........................................................................................................23 Figure 8: Hash_DRBG ...............................................................................................................................39 Figure 9: HMAC_DRBG Generate Function.............................................................................................43 Figure 10: HMAC_DRBG_Update Function .............................................................................................44 Figure 11: CTR_DRBG Update Function .................................................................................................48 Figure 12: CTR-DRBG................................................................................................................................50

## Role in Source Document
This function is grounded in SP 800-90A Rev. 1 and traced to 10.1.2.2 The HMAC_DRBG Update Function (Update).

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p008_hmac_drbg_update_001]]

## Evidence
- Pages 8 to 8: List of Figures Figure 1: DRBG Functional Model............................................................................................................11 Figure 2: DRBG Instantiation....................................................................................................................13 Figure 3: DRBG Mechanism Functions within a Single Device.............................................................16 Figure 4: Distributed DRBG Mechanism Functions ...............................................................................17 Figure 5: Seed Construction for Instantiat...
- Evidence notes: [[EV_90A_p008_hmac_drbg_update_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_90A_p008_hmac_drbg_update_001]]

## Incoming edges
- [[EV_90A_p008_hmac_drbg_update_001]] -> `references`
- [[Figure_10_HMAC_DRBG_Update_Function|Figure 10. HMAC_DRBG_Update Function]] -> `summarizes`
- [[HMAC_DRBG]] -> `uses`
