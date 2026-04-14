---
id: evidence-sp90b-section-2-3-3-healthtest-an-interface-to-the-entropy-source
title: EV_sp80090b_p015_2_3_3_healthtest_an_interface_to_the_entropy_source_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 15
page_end: 16
section_refs:
  - "2.3.3 HealthTest: An Interface to the Entropy Source"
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
  - "2.3.3 HealthTest: An Interface to the Entropy Source"
---

# EV_sp80090b_p015_2_3_3_healthtest_an_interface_to_the_entropy_source_001

## Evidence text
2.3.3 HealthTest: An Interface to the Entropy Source

A HealthTest call is a request to the entropy source to conduct a test of its health. Note that it may not be necessary to include a separate HealthTest interface if the execution of the tests can be initiated in another manner that is acceptable to FIPS 140 [FIPS140] validation. HealthTest Input: type_of_test_requested: A bitstring that indicates the type or suite of tests to be performed (this may vary from one entropy source to another). Output: status: A Boolean value that is TRUE if the entropy source passed the requested test, and is FALSE otherwise.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 2.3.3 HealthTest: An Interface to the Entropy Source. It supports [[SP800-90B_2.3.3_HealthTest_An_Interface_to_the_Entropy_Source|2.3.3 HealthTest: An Interface to the Entropy Source]].

## Relations
- Parent: [[SP800-90B_2.3.3_HealthTest_An_Interface_to_the_Entropy_Source|2.3.3 HealthTest: An Interface to the Entropy Source]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_2.3.3_HealthTest_An_Interface_to_the_Entropy_Source|2.3.3 HealthTest: An Interface to the Entropy Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_2.3.3_HealthTest_An_Interface_to_the_Entropy_Source|2.3.3 HealthTest: An Interface to the Entropy Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_2.3.3_HealthTest_An_Interface_to_the_Entropy_Source|2.3.3 HealthTest: An Interface to the Entropy Source]]

## Incoming edges
- [[SP800-90B_2.3.3_HealthTest_An_Interface_to_the_Entropy_Source|2.3.3 HealthTest: An Interface to the Entropy Source]] -> `evidenced_by`
- [[SP800-90B_2.3.3_HealthTest_An_Interface_to_the_Entropy_Source|2.3.3 HealthTest: An Interface to the Entropy Source]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
