---
id: sp90b-section-3-entropy-source-validation
title: 3 Entropy Source Validation
type: section
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 17
page_end: 29
section_refs:
  - 3 Entropy Source Validation
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# 3 Entropy Source Validation

## Definition
3 Entropy Source Validation

Entropy source validation is necessary in order to obtain assurance that all relevant requirements of this Recommendation are met. This Recommendation provides requirements for validating an entropy source at a stated entropy rate. Validation consists of testing by an NVLAP-accredited laboratory against the requirements of SP 800-90B, followed by a review of the results by CAVP and CMVP. Validation provides additional assurance that adequate entropy is provided by the source and may be necessary to satisfy some legal restrictions, policies, and/or directives of various organizations.

The validation of an entropy source presents many challenges. No other part of an RBG is so dependent on the technological and environmental details of an implementation. At the same time,

the proper operation of the entropy source is essential to the security of an RBG. The developer should make every effort to design an entropy source that can be shown to serve as a consistent source of entropy, producing bitstrings that can provide entropy at a rate that meets (or exceeds) a specified value. In order to design an entropy source that provides an adequate amount of entropy per output bitstring, the developer must be able to accurately estimate the amount of entropy that can be provided by sampling its (digitized) noise source. The developer must also understand the behavior of the other components included in the entropy source, since the interactions between the various components may affect any assessment of the entropy that can be provided by an implementation of the design. For example, if it is known that the raw noise-source output is biased, appropriate conditioning components can be included in the design to reduce the bias of the entropy source output to a tolerable level before any bits are output from the entropy source.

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

Validation at entrop

## Role in Source Document
This section is grounded in SP 800-90B and traced to 3 Entropy Source Validation.

## Relations
- Parent: [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: [[EV_sp80090b_p017_3_entropy_source_validation_001]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p017_3_entropy_source_validation_001]]

## Evidence
- Pages 17 to 29: 3 Entropy Source Validation Entropy source validation is necessary in order to obtain assurance that all relevant requirements of this Recommendation are met. This Recommendation provides requirements for validating an entropy source at a stated entropy rate. Validation consists of testing by an NVLAP-accredited laboratory against the requirements of SP 800-90B, followed by a review of the results by CAVP and CMVP. Validation provides additional assurance that adequate entropy is provided by the source and may be necessary to satisfy some legal restrictions, policies, and/or directives of v...
- Evidence notes: [[EV_sp80090b_p017_3_entropy_source_validation_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- `evidenced_by` -> [[EV_sp80090b_p017_3_entropy_source_validation_001]]
- `includes` -> [[EV_sp80090b_p017_3_entropy_source_validation_001]]

## Incoming edges
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_section`
- [[EV_sp80090b_p017_3_entropy_source_validation_001]] -> `references`
