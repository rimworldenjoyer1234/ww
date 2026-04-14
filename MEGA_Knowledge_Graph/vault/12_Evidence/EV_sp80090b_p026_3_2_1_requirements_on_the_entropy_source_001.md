---
id: evidence-sp90b-section-3-2-1-requirements-on-the-entropy-source
title: EV_sp80090b_p026_3_2_1_requirements_on_the_entropy_source_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 26
page_end: 26
section_refs:
  - 3.2.1 Requirements on the Entropy Source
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
  - 3.2.1 Requirements on the Entropy Source
---

# EV_sp80090b_p026_3_2_1_requirements_on_the_entropy_source_001

## Evidence text
3.2.1 Requirements on the Entropy Source

The intent of these requirements is to assist the developer in designing/implementing an entropy source that can provide outputs with a consistent amount of entropy and to produce the required documentation for entropy source validation.

1. The entire design of the entropy source shall be documented, including the interaction of

the components specified in Section 2.2. The documentation shall justify why the entropy source can be relied upon to produce bits with entropy. 2. Documentation shall describe the operation of the entropy source, including how the entropy source works, and how to obtain data from within the entropy source for validation testing. 3. Documentation shall describe the range of operating conditions (e.g., temperature range, voltages, system activity, etc.) under which the entropy source is claimed to operate correctly. The entropy source outputs are expected to have similar entropy rates in this specified range of operating conditions. 4. The entropy source shall have a well-defined (conceptual) security boundary. This security boundary shall be documented; the documentation shall include a description of the content of the security boundary. 5. When a conditioning component is not used, the output from the entropy source is the output of the noise source, and no additional interface is required. In this case, the noise- source output is available during both validation testing and normal operation. When a conditioning component is included in the entropy source, the output from the entropy source is the output of the conditioning component, and an additional interface is required to access the noise-source output. In this case, the noise-source output shall be accessible via the interface during validation testing, but the interface may be disabled otherwise. The designer shall fully document the method used to get access to the raw noise source samples. If the noise-source interface is not disabled d

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.2.1 Requirements on the Entropy Source. It supports [[SP800-90B_3.2.1_Requirements_on_the_Entropy_Source|3.2.1 Requirements on the Entropy Source]].

## Relations
- Parent: [[SP800-90B_3.2.1_Requirements_on_the_Entropy_Source|3.2.1 Requirements on the Entropy Source]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.2.1_Requirements_on_the_Entropy_Source|3.2.1 Requirements on the Entropy Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.2.1_Requirements_on_the_Entropy_Source|3.2.1 Requirements on the Entropy Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.2.1_Requirements_on_the_Entropy_Source|3.2.1 Requirements on the Entropy Source]]

## Incoming edges
- [[SP800-90B_3.2.1_Requirements_on_the_Entropy_Source|3.2.1 Requirements on the Entropy Source]] -> `evidenced_by`
- [[SP800-90B_3.2.1_Requirements_on_the_Entropy_Source|3.2.1 Requirements on the Entropy Source]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
