---
id: sp90a-function-generate-function
title: Generate Function
type: function
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 8
page_end: 8
section_refs:
  - 9.3.1 The Generate Function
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

# Generate Function

## Definition
List of Figures Figure 1: DRBG Functional Model............................................................................................................11 Figure 2: DRBG Instantiation....................................................................................................................13 Figure 3: DRBG Mechanism Functions within a Single Device.............................................................16 Figure 4: Distributed DRBG Mechanism Functions ...............................................................................17 Figure 5: Seed Construction for Instantiation.........................................................................................18 Figure 6: Seed Construction for Reseeding............................................................................................18 Figure 7: Sequence of DRBG States ........................................................................................................23 Figure 8: Hash_DRBG ...............................................................................................................................39 Figure 9: HMAC_DRBG Generate Function.............................................................................................43 Figure 10: HMAC_DRBG_Update Function .............................................................................................44 Figure 11: CTR_DRBG Update Function .................................................................................................48 Figure 12: CTR-DRBG................................................................................................................................50

## Role in Source Document
This function is grounded in SP 800-90A Rev. 1 and traced to 9.3.1 The Generate Function.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[Known_Answer_Testing|Known Answer Testing]]
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p008_generate_function_001]]

## Evidence
- Pages 8 to 8: List of Figures Figure 1: DRBG Functional Model............................................................................................................11 Figure 2: DRBG Instantiation....................................................................................................................13 Figure 3: DRBG Mechanism Functions within a Single Device.............................................................16 Figure 4: Distributed DRBG Mechanism Functions ...............................................................................17 Figure 5: Seed Construction for Instantiat...
- Evidence notes: [[EV_90A_p008_generate_function_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_90A_p008_generate_function_001]]

## Incoming edges
- [[DRBG_Mechanism|DRBG Mechanism]] -> `has_function`
- [[EV_90A_p008_generate_function_001]] -> `references`
- [[Output_Function|Output Function]] -> `related_to`
- [[State_Transition_Function|State Transition Function]] -> `related_to`
- [[Figure_3_DRBG_Mechanism_Functions_within_a_Single_Device|Figure 3. DRBG Mechanism Functions within a Single Device]] -> `summarizes`
- [[Figure_9_HMAC_DRBG_Generate_Function|Figure 9. HMAC_DRBG Generate Function]] -> `summarizes`
- [[Known_Answer_Testing|Known Answer Testing]] -> `tests`
