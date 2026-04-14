---
id: evidence-sp90b-section-3-1-validation-process
title: EV_sp80090b_p017_3_1_validation_process_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 17
page_end: 25
section_refs:
  - 3.1 Validation Process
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
  - 3.1 Validation Process
---

# EV_sp80090b_p017_3_1_validation_process_001

## Evidence text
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

Figure 2 Entropy Estimation 10 Strategy 1. A sequential dataset of at least 1 000 000 sample values obtained directly from the noise source (i.e., raw data) shall be collected for validation 2. If the generation of 1 000 000 consecutive samples is not possible, the concatenation of several smaller sets of consecutive samples (generated using the same noise source) is allowed. Smaller sets shall contain at least 1000 samples. The concatenated dataset shall contain at least 1 000 000 samples. 2. If the entropy source includes a conditioning component that is not listed in Section 3.1.5.1.1, a conditioned sequential dataset of at least 1 000 000 consecutive conditioning component outputs shall be collected for validation. The output of the conditioning component shall be concatenated in the order in which it

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1 Validation Process. It supports [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]].

## Relations
- Parent: [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]]

## Incoming edges
- [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]] -> `evidenced_by`
- [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
