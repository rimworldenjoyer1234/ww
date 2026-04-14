---
id: sp90b-procedure-validation-process
title: Validation Process
type: procedure
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 10
page_end: 10
section_refs:
  - 3.1 Validation Process
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - procedure
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Validation Process

## Definition
3.1 Validation Process

An entropy source may be submitted to an accredited lab for validation testing by the developer or any entity with an interest in having an entropy source validated. After the entropy source is submitted for validation, the lab will examine all documentation and theoretical justifications submitted. The lab will evaluate these claims, and may ask for more evidence or clarification.

The general flow of entropy source validation testing is summarized in Figure 2. The following sections describe the details of the validation testing process.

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

3. For the restart tests (see Section 3.1.4), the entropy source must be restarted 1000 times; for each restart, 1000 consecutive samples shall be collected directly from the noise source. The restart data shall be extracted whenever the noise source is ready and able to provide data that can be used for producing entropy source output. This data is stored in a 1000×1000 restart matrix M, where M[i][j] represents the jth sample from the ith restart.

3.1.2 Determining the track: IID track vs. non-IID track

In this Recommendation, entropy estimation is done using two different tracks: an IID-track and a non-IID track. The IID-track (see Section 6.1) is used for entropy sources that generate IID (independent and identically distributed) samples, whereas th

## Role in Source Document
This procedure is grounded in SP 800-90B and traced to 3.1 Validation Process.

## Relations
- Parent: None recorded.
- Children: [[SP800-90B_Data_Collection|Data Collection]], [[SP800-90B_IID_track|IID track]], [[SP800-90B_Non-IID_track|Non-IID track]], [[SP800-90B_Non-vetted_Conditioning_Component|Non-vetted Conditioning Component]], [[SP800-90B_Restart_Tests|Restart Tests]], [[SP800-90B_Vetted_Conditioning_Component|Vetted Conditioning Component]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p010_validation_process_001]]

## Evidence
- Pages 10 to 10: 3.1 Validation Process An entropy source may be submitted to an accredited lab for validation testing by the developer or any entity with an interest in having an entropy source validated. After the entropy source is submitted for validation, the lab will examine all documentation and theoretical justifications submitted. The lab will evaluate these claims, and may ask for more evidence or clarification. The general flow of entropy source validation testing is summarized in Figure 2. The following sections describe the details of the validation testing process. 3.1.1 Data Collection The sub...
- Evidence notes: [[EV_sp80090b_p010_validation_process_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]]
- `evidenced_by` -> [[EV_sp80090b_p010_validation_process_001]]
- `includes` -> [[SP800-90B_Data_Collection|Data Collection]]
- `includes` -> [[SP800-90B_IID_track|IID track]]
- `includes` -> [[SP800-90B_Non-IID_track|Non-IID track]]
- `includes` -> [[SP800-90B_Non-vetted_Conditioning_Component|Non-vetted Conditioning Component]]
- `includes` -> [[SP800-90B_Restart_Tests|Restart Tests]]
- `includes` -> [[SP800-90B_Vetted_Conditioning_Component|Vetted Conditioning Component]]

## Incoming edges
- [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]] -> `defines`
- [[EV_sp80090b_p010_validation_process_001]] -> `references`
- [[SP800-90B_Figure_2_Entropy_Estimation_Strategy|Figure 2. Entropy Estimation Strategy]] -> `summarizes`
