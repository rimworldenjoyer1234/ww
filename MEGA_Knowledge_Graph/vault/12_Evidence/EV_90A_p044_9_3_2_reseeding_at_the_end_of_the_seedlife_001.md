---
id: evidence-sp90a-section-9-3-2-reseeding-at-the-end-of-the-seedlife
title: EV_90A_p044_9_3_2_reseeding_at_the_end_of_the_seedlife_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 44
page_end: 44
section_refs:
  - 9.3.2 Reseeding at the End of the Seedlife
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
  - 9.3.2 Reseeding at the End of the Seedlife
---

# EV_90A_p044_9_3_2_reseeding_at_the_end_of_the_seedlife_001

## Evidence text
9.3.2 Reseeding at the End of the Seedlife

When pseudorandom bits are requested by a consuming application, the generate function checks whether or not a reseed is required by comparing the counter within the internal state (see Section 8.3) against a predetermined reseed interval for the DRBG implementation. This is specified in the generate process (see Section 9.3.1) as follows: a. Step 6 clears the reseed_required_flag. b. Step 7 checks the value of the reseed_required_flag. At this time, the reseed_required_flag is clear, so step 7 is skipped unless prediction resistance was requested by the consuming application. For the purposes of this explanation, assume that prediction resistance was not requested. c. Step 8 calls the Generate_algorithm, which checks whether a reseed is required. If it is required, an appropriate status is returned. d. Step 9 checks the status returned by the Generate_algorithm. If the status does not indicate that a reseed is required, the generate process continues with step 10. e. However, if the status indicates that a reseed is required (see step 9), then the reseed_required_flag is set, the prediction_resistance_request indicator is set if the instantiation is capable of performing prediction resistance, and processing continues by going back to step 7. This is intended to obtain fresh entropy for reseeding at the end of the reseed interval whenever access to fresh entropy is available (see the concept of Live Entropy Sources in [SP 800-90C]). f. The substeps in step 7 are executed. The reseed function is called; any additional_input provided by the consuming application in the generate request is used during reseeding. The new values of the internal state are acquired, any additional_input provided by the consuming application in the generate request is replaced by a Null string, and the reseed_required_flag is cleared. g. The generate algorithm is called (again) in step 8, the check of the returned status is made in step 9, and (p

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 9.3.2 Reseeding at the End of the Seedlife. It supports [[9.3.2_Reseeding_at_the_End_of_the_Seedlife|9.3.2 Reseeding at the End of the Seedlife]].

## Relations
- Parent: [[9.3.2_Reseeding_at_the_End_of_the_Seedlife|9.3.2 Reseeding at the End of the Seedlife]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[9.3.2_Reseeding_at_the_End_of_the_Seedlife|9.3.2 Reseeding at the End of the Seedlife]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[9.3.2_Reseeding_at_the_End_of_the_Seedlife|9.3.2 Reseeding at the End of the Seedlife]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[9.3.2_Reseeding_at_the_End_of_the_Seedlife|9.3.2 Reseeding at the End of the Seedlife]]

## Incoming edges
- [[9.3.2_Reseeding_at_the_End_of_the_Seedlife|9.3.2 Reseeding at the End of the Seedlife]] -> `evidenced_by`
- [[9.3.2_Reseeding_at_the_End_of_the_Seedlife|9.3.2 Reseeding at the End of the Seedlife]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
