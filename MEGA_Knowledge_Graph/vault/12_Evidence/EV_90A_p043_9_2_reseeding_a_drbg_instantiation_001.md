---
id: evidence-sp90a-section-9-2-reseeding-a-drbg-instantiation
title: EV_90A_p043_9_2_reseeding_a_drbg_instantiation_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 43
page_end: 45
section_refs:
  - 9.2 Reseeding a DRBG Instantiation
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
  - 9.2 Reseeding a DRBG Instantiation
---

# EV_90A_p043_9_2_reseeding_a_drbg_instantiation_001

## Evidence text
9.2 If the prediction_resistance_flag is set, then set the prediction_resistance request indication. 9.3 Go to step 7. 10. Replace the old working_state in the internal state of the DRBG instantiation (e.g., as indicated by state_handle) with the values of new_working_state. 11. Return (SUCCESS, pseudorandom_bits). Implementation notes: If a reseed capability is not supported, or a reseed is not desired, then generate process steps 6 and 7 are removed; generate process step 9 is replaced by: 9. If status indicates that a reseed is required before the requested bits can be generated, then 9.1 status = Uninstantiate_function (state_handle). 9.2 Return an indication that the DRBG instantiation can no longer be used.

9.3.2 Reseeding at the End of the Seedlife

When pseudorandom bits are requested by a consuming application, the generate function checks whether or not a reseed is required by comparing the counter within the internal state (see Section 8.3) against a predetermined reseed interval for the DRBG implementation. This is specified in the generate process (see Section 9.3.1) as follows: a. Step 6 clears the reseed_required_flag. b. Step 7 checks the value of the reseed_required_flag. At this time, the reseed_required_flag is clear, so step 7 is skipped unless prediction resistance was requested by the consuming application. For the purposes of this explanation, assume that prediction resistance was not requested. c. Step 8 calls the Generate_algorithm, which checks whether a reseed is required. If it is required, an appropriate status is returned. d. Step 9 checks the status returned by the Generate_algorithm. If the status does not indicate that a reseed is required, the generate process continues with step 10. e. However, if the status indicates that a reseed is required (see step 9), then the reseed_required_flag is set, the prediction_resistance_request indicator is set if the instantiation is capable of performing prediction resistance, and processing con

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 9.2 Reseeding a DRBG Instantiation. It supports [[9.2_Reseeding_a_DRBG_Instantiation|9.2 Reseeding a DRBG Instantiation]].

## Relations
- Parent: [[9.2_Reseeding_a_DRBG_Instantiation|9.2 Reseeding a DRBG Instantiation]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[9.2_Reseeding_a_DRBG_Instantiation|9.2 Reseeding a DRBG Instantiation]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[9.2_Reseeding_a_DRBG_Instantiation|9.2 Reseeding a DRBG Instantiation]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[9.2_Reseeding_a_DRBG_Instantiation|9.2 Reseeding a DRBG Instantiation]]

## Incoming edges
- [[9.2_Reseeding_a_DRBG_Instantiation|9.2 Reseeding a DRBG Instantiation]] -> `evidenced_by`
- [[9.2_Reseeding_a_DRBG_Instantiation|9.2 Reseeding a DRBG Instantiation]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
