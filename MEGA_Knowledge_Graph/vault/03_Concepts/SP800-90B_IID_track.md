---
id: sp90b-concept-iid-track
title: IID track
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 18
page_end: 18
section_refs:
  - "3.1.2 Determining the track: IID track vs. non-IID track"
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# IID track

## Definition
3.1.2 Determining the track: IID track vs. non-IID track

In this Recommendation, entropy estimation is done using two different tracks: an IID-track and a non-IID track. The IID-track (see Section 6.1) is used for entropy sources that generate IID (independent and identically distributed) samples, whereas the non-IID track (see Section 6.2) is used for noise sources that do not generate IID samples.

The track selection is done based on the following rules. The IID track shall be used only when all of the following conditions are satisfied:

1. The submitter makes an IID claim on the noise source, based on the submitter’s analysis of the design. The submitter shall provide rationale for the IID claim. 2. The sequential dataset described in item 1 of Section 3.1.1 is tested using the statistical tests described in Section 5 to verify the IID assumption, and the IID assumption is verified (i.e., there is no evidence that the data is not IID). 3. The row and column datasets described in item 3 of Section 3.1.1 are tested using the statistical tests described in Section 5 to verify the IID assumption, and the IID assumption is verified.

2 Providing additional data beyond what is required will result in more accurate entropy estimates. Lack of sufficient data may result in lower entropy estimates due to the necessity of mapping down the output values (see Section 6.4). It is recommended that, if possible, more data than is required be collected for validation. However, it is assumed in subsequent text that only the required data has been collected. 4. If a conditioning component that is not listed in Section 3.1.5.1.1 is used, the conditioned sequential dataset (described in item 2 of Section 3.1.1) is tested using the statistical tests described in Section 5 to verify the IID assumption, and the IID assumption is verified. If any of these conditions are not met, the estimation process shall follow the non-IID track.

## Role in Source Document
This concept is grounded in SP 800-90B and traced to 3.1.2 Determining the track: IID track vs. non-IID track.

## Relations
- Parent: [[SP800-90B_Validation_Process|Validation Process]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p018_iid_track_001]]

## Evidence
- Pages 18 to 18: 3.1.2 Determining the track: IID track vs. non-IID track In this Recommendation, entropy estimation is done using two different tracks: an IID-track and a non-IID track. The IID-track (see Section 6.1) is used for entropy sources that generate IID (independent and identically distributed) samples, whereas the non-IID track (see Section 6.2) is used for noise sources that do not generate IID samples. The track selection is done based on the following rules. The IID track shall be used only when all of the following conditions are satisfied: 1. The submitter makes an IID claim on the noise so...
- Evidence notes: [[EV_sp80090b_p018_iid_track_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_3.1.2_Determining_the_track_IID_track_vs._non-IID_track|3.1.2 Determining the track: IID track vs. non-IID track]]
- `evidenced_by` -> [[EV_sp80090b_p018_iid_track_001]]

## Incoming edges
- [[SP800-90B_3.1.2_Determining_the_track_IID_track_vs._non-IID_track|3.1.2 Determining the track: IID track vs. non-IID track]] -> `defines`
- [[SP800-90B_Validation_Process|Validation Process]] -> `includes`
- [[EV_sp80090b_p018_iid_track_001]] -> `references`
- [[SP800-90B_Figure_2_Entropy_Estimation_Strategy|Figure 2. Entropy Estimation Strategy]] -> `summarizes`
- [[SP800-90B_Figure_4_Generic_Structure_for_Permutation_Testing|Figure 4. Generic Structure for Permutation Testing]] -> `summarizes`
- [[SP800-90B_Figure_5_Pseudo-code_of_the_Fisher-Yates_Shuffle|Figure 5. Pseudo-code of the Fisher-Yates Shuffle]] -> `summarizes`
