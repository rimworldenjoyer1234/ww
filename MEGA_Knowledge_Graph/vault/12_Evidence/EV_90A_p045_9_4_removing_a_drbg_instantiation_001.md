---
id: evidence-sp90a-section-9-4-removing-a-drbg-instantiation
title: EV_90A_p045_9_4_removing_a_drbg_instantiation_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 45
page_end: 46
section_refs:
  - 9.4 Removing a DRBG Instantiation
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 9.4 Removing a DRBG Instantiation
---

# EV_90A_p045_9_4_removing_a_drbg_instantiation_001

## Evidence text
9.4 Removing a DRBG Instantiation

The internal state for an instantiation may need to be “released” by erasing (i.e., zeroizing) the contents of the internal state. The uninstantiate function: 1. Checks the input parameter for validity, and 2. Empties the internal state. The following or an equivalent process shall be used to remove (i.e., uninstantiate) a DRBG instantiation: Uninstantiate_function (state_handle): 1. state_handle: A pointer or index that indicates the internal state to be “released”. If a state handle is not used by an implementation because the implementation does not support multiple simultaneous instantiations, a state_handle is not provided as input. In this case, uninstantiate process step 1 is omitted, and process step 2 erases the internal state. Output to a consuming application after uninstantiation: 1. status: The status returned from the function. Information retained within the DRBG mechanism boundary after uninstantiation: 1. An empty internal state. Uninstantiate Process: 1. If state_handle indicates an invalid state, then return (ERROR_FLAG). 2. Erase the contents of the internal state indicated by state_handle. 3. Return (SUCCESS). 10 DRBG Algorithm Specifications Several DRBG mechanisms are specified in this Recommendation. The selection of a DRBG mechanism depends on several factors, including the security strength to be supported and what cryptographic primitives are available. An analysis of the consuming application’s requirements for random numbers should be conducted in order to select an appropriate DRBG mechanism. Conversion specifications required for the DRBG mechanism implementations (e.g., between integers and bitstrings) are provided in Appendix A. Pseudocode examples for each DRBG mechanism are provided in Appendix B. A detailed discussion on DRBG mechanism selection is provided in Appendix C. Examples for determining correct implementation of each DRBG are available at http://csrc.nist.gov/groups/ST/toolkit/examples.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 9.4 Removing a DRBG Instantiation. It supports [[9.4_Removing_a_DRBG_Instantiation|9.4 Removing a DRBG Instantiation]].

## Relations
- Parent: [[9.4_Removing_a_DRBG_Instantiation|9.4 Removing a DRBG Instantiation]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[9.4_Removing_a_DRBG_Instantiation|9.4 Removing a DRBG Instantiation]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[9.4_Removing_a_DRBG_Instantiation|9.4 Removing a DRBG Instantiation]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[9.4_Removing_a_DRBG_Instantiation|9.4 Removing a DRBG Instantiation]]

## Incoming edges
- [[9.4_Removing_a_DRBG_Instantiation|9.4 Removing a DRBG Instantiation]] -> `evidenced_by`
- [[9.4_Removing_a_DRBG_Instantiation|9.4 Removing a DRBG Instantiation]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
