---
id: evidence-sp90b-section-3-1-2-determining-the-track-iid-track-vs-non-iid-track
title: EV_sp80090b_p019_3_1_2_determining_the_track_iid_track_vs_non_iid_track_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 19
page_end: 20
section_refs:
  - "3.1.2 Determining the track: IID track vs. non-IID track"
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
  - "3.1.2 Determining the track: IID track vs. non-IID track"
---

# EV_sp80090b_p019_3_1_2_determining_the_track_iid_track_vs_non_iid_track_001

## Evidence text
3.1.2 Determining the track: IID track vs. non-IID track

In this Recommendation, entropy estimation is done using two different tracks: an IID-track and a non-IID track. The IID-track (see Section 6.1) is used for entropy sources that generate IID (independent and identically distributed) samples, whereas the non-IID track (see Section 6.2) is used for noise sources that do not generate IID samples.

The track selection is done based on the following rules. The IID track shall be used only when all of the following conditions are satisfied:

1. The submitter makes an IID claim on the noise source, based on the submitter’s analysis of the design. The submitter shall provide rationale for the IID claim. 2. The sequential dataset described in item 1 of Section 3.1.1 is tested using the statistical tests described in Section 5 to verify the IID assumption, and the IID assumption is verified (i.e., there is no evidence that the data is not IID). 3. The row and column datasets described in item 3 of Section 3.1.1 are tested using the statistical tests described in Section 5 to verify the IID assumption, and the IID assumption is verified.

2 Providing additional data beyond what is required will result in more accurate entropy estimates. Lack of sufficient data may result in lower entropy estimates due to the necessity of mapping down the output values (see Section 6.4). It is recommended that, if possible, more data than is required be collected for validation. However, it is assumed in subsequent text that only the required data has been collected. 4. If a conditioning component that is not listed in Section 3.1.5.1.1 is used, the conditioned sequential dataset (described in item 2 of Section 3.1.1) is tested using the statistical tests described in Section 5 to verify the IID assumption, and the IID assumption is verified. If any of these conditions are not met, the estimation process shall follow the non-IID track.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1.2 Determining the track: IID track vs. non-IID track. It supports [[SP800-90B_3.1.2_Determining_the_track_IID_track_vs._non-IID_track|3.1.2 Determining the track: IID track vs. non-IID track]].

## Relations
- Parent: [[SP800-90B_3.1.2_Determining_the_track_IID_track_vs._non-IID_track|3.1.2 Determining the track: IID track vs. non-IID track]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.2_Determining_the_track_IID_track_vs._non-IID_track|3.1.2 Determining the track: IID track vs. non-IID track]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1.2_Determining_the_track_IID_track_vs._non-IID_track|3.1.2 Determining the track: IID track vs. non-IID track]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1.2_Determining_the_track_IID_track_vs._non-IID_track|3.1.2 Determining the track: IID track vs. non-IID track]]

## Incoming edges
- [[SP800-90B_3.1.2_Determining_the_track_IID_track_vs._non-IID_track|3.1.2 Determining the track: IID track vs. non-IID track]] -> `evidenced_by`
- [[SP800-90B_3.1.2_Determining_the_track_IID_track_vs._non-IID_track|3.1.2 Determining the track: IID track vs. non-IID track]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
