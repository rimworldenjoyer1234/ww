---
id: evidence-sp90b-section-3-1-1-data-collection
title: EV_sp80090b_p017_3_1_1_data_collection_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 17
page_end: 19
section_refs:
  - 3.1.1 Data Collection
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
  - 3.1.1 Data Collection
---

# EV_sp80090b_p017_3_1_1_data_collection_001

## Evidence text
3.1.1 Data Collection

The submitter provides the following inputs for entropy estimation, according to the requirements presented in Section 3.2.4. Start validation

Data collection (Section 3.1.1)

Non-IID track Determine the track

(Section 3.1.2)

IID track

Estimate entropy - IID track Estimate entropy - Non-IID (Section 6.1) track (Section 6.2)

Apply Restart Tests (Section 3.1.4)

No Pass restart tests?

Yes

Update entropy estimate (Section 3.1.4)

No Is conditioning used?

Yes

Update entropy estimate (Section 3.1.5)

Validation at entropy Validation fails. No estimate. entropy estimate awarded.

Figure 2 Entropy Estimation 10 Strategy 1. A sequential dataset of at least 1 000 000 sample values obtained directly from the noise source (i.e., raw data) shall be collected for validation 2. If the generation of 1 000 000 consecutive samples is not possible, the concatenation of several smaller sets of consecutive samples (generated using the same noise source) is allowed. Smaller sets shall contain at least 1000 samples. The concatenated dataset shall contain at least 1 000 000 samples. 2. If the entropy source includes a conditioning component that is not listed in Section 3.1.5.1.1, a conditioned sequential dataset of at least 1 000 000 consecutive conditioning component outputs shall be collected for validation. The output of the conditioning component shall be concatenated in the order in which it was generated and treated as a binary string for testing purposes. Note that the data collected from the noise source for validation may be used as input to the conditioning component for the collection of conditioned output values.

3. For the restart tests (see Section 3.1.4), the entropy source must be restarted 1000 times; for each restart, 1000 consecutive samples shall be collected directly from the noise source. The restart data shall be extracted whenever the noise source is ready and able to provide data that can be used for producing entropy source outpu

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1.1 Data Collection. It supports [[SP800-90B_3.1.1_Data_Collection|3.1.1 Data Collection]].

## Relations
- Parent: [[SP800-90B_3.1.1_Data_Collection|3.1.1 Data Collection]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.1_Data_Collection|3.1.1 Data Collection]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1.1_Data_Collection|3.1.1 Data Collection]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1.1_Data_Collection|3.1.1 Data Collection]]

## Incoming edges
- [[SP800-90B_3.1.1_Data_Collection|3.1.1 Data Collection]] -> `evidenced_by`
- [[SP800-90B_3.1.1_Data_Collection|3.1.1 Data Collection]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
