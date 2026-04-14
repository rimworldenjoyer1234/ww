---
id: evidence-sp90b-section-3-1-5-entropy-estimation-for-entropy-sources-using-a-conditioning-component
title: EV_sp80090b_p022_3_1_5_entropy_estimation_for_entropy_sources_using_a_conditioning_component_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 22
page_end: 25
section_refs:
  - 3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component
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
  - 3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component
---

# EV_sp80090b_p022_3_1_5_entropy_estimation_for_entropy_sources_using_a_conditioning_component_001

## Evidence text
3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component

The optional conditioning component gets inputs from the noise source and generates the output of the entropy source. The size of the input and the output of the conditioning component in bits, denoted as nin and nout, respectively, shall be fixed and shall be specified by the submitter. Noise source outputs are concatenated to construct nin-bit input to the conditioning function. The entropy of the input, denoted hin, depends on the number of samples needed to construct the nin-bit input. If w samples are needed, then hin is estimated to be w×h bits. The size of the conditioning component input shall be a multiple of the size of the noise source output.

Since the conditioning component is deterministic, the entropy of the output is at most hin. However, the conditioning component may reduce the entropy of the output. The entropy of the output from the conditioning component is denoted as hout, i.e., hout bits of entropy are contained within the nout-bit output. The entropy of the output also depends on the internals of the conditioning components. In this Recommendation, the narrowest internal width within the

3 The experiments done for each row or column are considered to be independent. conditioning component is denoted as nw. A discussion on the narrowest internal width is given in Appendix E.

nin bits with nout bits with Noise hin bits of entropy Conditioning hout bits of entropy Source Component nw Output

Figure 3 Entropy of the Conditioning Component

The optional conditioning component can be designed in various ways. Section 3.1.5.1.1 provides a list of vetted cryptographic algorithms/functions for conditioning the noise source outputs.

Submitters are allowed to use other conditioning components. If a conditioning component from Section 3.1.5.1.1 is used, the entropy estimation is performed as described in Section 3.1.5.1.2; if a non-listed algorithm is used, the entropy estim

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component. It supports [[SP800-90B_3.1.5_Entropy_Estimation_for_Entropy_Sources_Using_a_Conditioning_Component|3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component]].

## Relations
- Parent: [[SP800-90B_3.1.5_Entropy_Estimation_for_Entropy_Sources_Using_a_Conditioning_Component|3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.5_Entropy_Estimation_for_Entropy_Sources_Using_a_Conditioning_Component|3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1.5_Entropy_Estimation_for_Entropy_Sources_Using_a_Conditioning_Component|3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1.5_Entropy_Estimation_for_Entropy_Sources_Using_a_Conditioning_Component|3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component]]

## Incoming edges
- [[SP800-90B_3.1.5_Entropy_Estimation_for_Entropy_Sources_Using_a_Conditioning_Component|3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component]] -> `evidenced_by`
- [[SP800-90B_3.1.5_Entropy_Estimation_for_Entropy_Sources_Using_a_Conditioning_Component|3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
