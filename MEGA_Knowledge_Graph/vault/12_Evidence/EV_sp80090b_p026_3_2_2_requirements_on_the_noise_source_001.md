---
id: evidence-sp90b-section-3-2-2-requirements-on-the-noise-source
title: EV_sp80090b_p026_3_2_2_requirements_on_the_noise_source_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 26
page_end: 27
section_refs:
  - 3.2.2 Requirements on the Noise Source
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
  - 3.2.2 Requirements on the Noise Source
---

# EV_sp80090b_p026_3_2_2_requirements_on_the_noise_source_001

## Evidence text
3.2.2 Requirements on the Noise Source

The entropy source will have no more entropy than that provided by the noise source, and as such, the noise source requires special attention during validation testing. This is partly due to the fundamental importance of the noise source (if it does not do its job, the entropy source will not provide the expected amount of security), and partly because the probabilistic nature of its behavior requires more complicated testing.

The requirements for the noise source are as follows:

1. The operation of the noise source shall be documented; this documentation shall include a description of how the noise source works, where the unpredictability comes from, and rationale for why the noise source provides acceptable entropy output, and should reference relevant, existing research and literature.

2. The behavior of the noise source shall be stationary (i.e., the probability distributions of the noise source outputs do not change when shifted in time). Documentation shall include why it

is believed that the entropy rate does not change significantly during normal operation. This can be in broad terms of where the unpredictability comes from and a rough description of the behavior of the noise source (to show that it is reasonable to assume that the behavior is stationary).

3. Documentation shall provide an explicit statement of the expected entropy provided by the noise source outputs and provide a technical argument for why the noise source can support that entropy rate. To support this, documentation may include a stochastic model of the noise source outputs, and an entropy estimation based on this stochastic model may be included.

4. The noise source state shall be protected from adversarial knowledge or influence to the greatest extent possible. The methods used for this shall be documented, including a description of the (conceptual) security boundary’s role in protecting the noise source from adversarial observation or infl

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.2.2 Requirements on the Noise Source. It supports [[SP800-90B_3.2.2_Requirements_on_the_Noise_Source|3.2.2 Requirements on the Noise Source]].

## Relations
- Parent: [[SP800-90B_3.2.2_Requirements_on_the_Noise_Source|3.2.2 Requirements on the Noise Source]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.2.2_Requirements_on_the_Noise_Source|3.2.2 Requirements on the Noise Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.2.2_Requirements_on_the_Noise_Source|3.2.2 Requirements on the Noise Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.2.2_Requirements_on_the_Noise_Source|3.2.2 Requirements on the Noise Source]]

## Incoming edges
- [[SP800-90B_3.2.2_Requirements_on_the_Noise_Source|3.2.2 Requirements on the Noise Source]] -> `evidenced_by`
- [[SP800-90B_3.2.2_Requirements_on_the_Noise_Source|3.2.2 Requirements on the Noise Source]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
