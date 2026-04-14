---
id: evidence-sp90a-section-11-4-1-errors-encountered-during-normal-operation
title: EV_90A_p074_11_4_1_errors_encountered_during_normal_operation_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 74
page_end: 74
section_refs:
  - 11.4.1 Errors Encountered During Normal Operation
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
  - 11.4.1 Errors Encountered During Normal Operation
---

# EV_90A_p074_11_4_1_errors_encountered_during_normal_operation_001

## Evidence text
11.4.1 Errors Encountered During Normal Operation

Many errors that occur during normal operation may be caused by a consuming application’s improper DRBG request or possibly the current unavailability of entropy; these errors are indicated by “ERROR_FLAG” in the pseudocode. In these cases, the consuming application user is responsible for correcting the request within the limits of the user’s organizational security policy. For example, if a failure indicating an invalid requested security strength is returned, a security strength higher than the DRBG or the DRBG instantiation can support has been requested. The user may reduce the requested security strength if the organization’s security policy allows the information to be protected using a lower security strength, or the user shall use an appropriately instantiated DRBG. Catastrophic errors (i.e., errors indicated by the CATASTROPHIC_ERROR_FLAG in the pseudocode) detected during normal operation shall be treated in the same manner as an error detected during health testing (see Section 11.4.2).

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 11.4.1 Errors Encountered During Normal Operation. It supports [[11.4.1_Errors_Encountered_During_Normal_Operation|11.4.1 Errors Encountered During Normal Operation]].

## Relations
- Parent: [[11.4.1_Errors_Encountered_During_Normal_Operation|11.4.1 Errors Encountered During Normal Operation]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[11.4.1_Errors_Encountered_During_Normal_Operation|11.4.1 Errors Encountered During Normal Operation]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[11.4.1_Errors_Encountered_During_Normal_Operation|11.4.1 Errors Encountered During Normal Operation]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[11.4.1_Errors_Encountered_During_Normal_Operation|11.4.1 Errors Encountered During Normal Operation]]

## Incoming edges
- [[11.4.1_Errors_Encountered_During_Normal_Operation|11.4.1 Errors Encountered During Normal Operation]] -> `evidenced_by`
- [[11.4.1_Errors_Encountered_During_Normal_Operation|11.4.1 Errors Encountered During Normal Operation]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
