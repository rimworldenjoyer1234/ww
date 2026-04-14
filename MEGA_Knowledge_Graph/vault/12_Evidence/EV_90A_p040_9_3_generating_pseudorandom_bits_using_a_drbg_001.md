---
id: evidence-sp90a-section-9-3-generating-pseudorandom-bits-using-a-drbg
title: EV_90A_p040_9_3_generating_pseudorandom_bits_using_a_drbg_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 40
page_end: 43
section_refs:
  - 9.3 Generating Pseudorandom Bits Using a DRBG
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
  - 9.3 Generating Pseudorandom Bits Using a DRBG
---

# EV_90A_p040_9_3_generating_pseudorandom_bits_using_a_drbg_001

## Evidence text
9.3 Generating Pseudorandom Bits Using a DRBG

This function is used to generate pseudorandom bits after instantiation or reseeding. The generate function: 1. Checks the validity of the input parameters. 2. Calls the reseed function to obtain sufficient entropy if the instantiation needs additional entropy because the end of the seedlife has been reached or prediction resistance is required; see Sections 9.3.2 and 9.3.3 for more information on reseeding at the end of the seedlife and on handling prediction resistance requests. 3. Generates the requested pseudorandom bits using the generate algorithm. 4. Updates the working state. 5. Returns the requested pseudorandom bits to the consuming application. 9.3.1 The Generate Function

Let outlen be the length of the output block of the cryptographic primitive (see Section 10). Let Generate_algorithm be a call to the appropriate generate algorithm for the DRBG mechanism (see Section 10), and let Reseed_function be a call to the reseed function in Section 9.2. The following or an equivalent process shall be used to generate pseudorandom bits. Generate_function (state_handle, requested_number_of_bits, requested_security_strength, prediction_resistance_request, additional_input): 1. state_handle: A pointer or index that indicates the internal state to be used. If a state handle is not used by an implementation because the implementation does not support multiple simultaneous instantiations, a state_handle is not provided as input. The state_handle is then omitted from the input parameter list in process step 7.1, generate process steps 1 and 7.3 are used to obtain the contents of the internal state, and process step 10 replaces the working_state of this internal state. 2. requested_number_of_bits: The number of pseudorandom bits to be returned from the generate function. The max_number_of_bits_per_request is implementation dependent, but shall be less than or equal to the value provided in Section 10 for a specific DRBG mech

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 9.3 Generating Pseudorandom Bits Using a DRBG. It supports [[9.3_Generating_Pseudorandom_Bits_Using_a_DRBG|9.3 Generating Pseudorandom Bits Using a DRBG]].

## Relations
- Parent: [[9.3_Generating_Pseudorandom_Bits_Using_a_DRBG|9.3 Generating Pseudorandom Bits Using a DRBG]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[9.3_Generating_Pseudorandom_Bits_Using_a_DRBG|9.3 Generating Pseudorandom Bits Using a DRBG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[9.3_Generating_Pseudorandom_Bits_Using_a_DRBG|9.3 Generating Pseudorandom Bits Using a DRBG]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[9.3_Generating_Pseudorandom_Bits_Using_a_DRBG|9.3 Generating Pseudorandom Bits Using a DRBG]]

## Incoming edges
- [[9.3_Generating_Pseudorandom_Bits_Using_a_DRBG|9.3 Generating Pseudorandom Bits Using a DRBG]] -> `evidenced_by`
- [[9.3_Generating_Pseudorandom_Bits_Using_a_DRBG|9.3 Generating Pseudorandom Bits Using a DRBG]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
