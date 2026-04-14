---
id: evidence-sp90b-section-3-1-3-initial-entropy-estimate
title: EV_sp80090b_p020_3_1_3_initial_entropy_estimate_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 20
page_end: 20
section_refs:
  - 3.1.3 Initial Entropy Estimate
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
  - 3.1.3 Initial Entropy Estimate
---

# EV_sp80090b_p020_3_1_3_initial_entropy_estimate_001

## Evidence text
3.1.3 Initial Entropy Estimate

The submitter shall provide an entropy estimate for the noise source outputs, which is based on the submitter’s analysis of the noise source (see Requirement 3 in Section 3.2.2). This estimate is denoted as Hsubmitter.

After determining the entropy estimation track, a min-entropy estimate per sample, denoted as

Horiginal, for the sequential dataset is calculated using the methods described in Section 6.1 (for the IID track) or Section 6.2 (for the non-IID track). If the alphabet size is greater than 256, it shall be reduced to at most 256 symbols (see Section 6.4).

If the sequential dataset is not binary, an additional entropy estimation (per bit), denoted Hbitstring, is estimated. First, the sequential dataset that contains L samples (each having n bits) is considered as a bitstring of size nL. The bits after the first 1 000 000 bits may be ignored. Then, the estimation is done based on the entropy estimation track, as specified in the previous paragraph, and Hbitstring is calculated. Then, the entropy per sample is estimated to be n×Hbitstring.

The initial entropy estimate of the noise source is calculated as HI = min (Horiginal, n×Hbitstring, Hsubmitter) for non-binary sources and as HI = min (Horiginal, Hsubmitter) for binary sources.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1.3 Initial Entropy Estimate. It supports [[SP800-90B_3.1.3_Initial_Entropy_Estimate|3.1.3 Initial Entropy Estimate]].

## Relations
- Parent: [[SP800-90B_3.1.3_Initial_Entropy_Estimate|3.1.3 Initial Entropy Estimate]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.3_Initial_Entropy_Estimate|3.1.3 Initial Entropy Estimate]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1.3_Initial_Entropy_Estimate|3.1.3 Initial Entropy Estimate]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1.3_Initial_Entropy_Estimate|3.1.3 Initial Entropy Estimate]]

## Incoming edges
- [[SP800-90B_3.1.3_Initial_Entropy_Estimate|3.1.3 Initial Entropy Estimate]] -> `evidenced_by`
- [[SP800-90B_3.1.3_Initial_Entropy_Estimate|3.1.3 Initial Entropy Estimate]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
