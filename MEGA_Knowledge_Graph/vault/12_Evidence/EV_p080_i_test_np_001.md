---
id: evidence-input-i-test-np
title: EV_p080_i_test_np_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 80
page_end: 80
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.3 INPUTS
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - I_TEST_NP
---

# EV_p080_i_test_np_001

## Evidence text
I_TEST_NP: Black-Box Testing Evidence for NPTRNGs 250. This input shall contain the results and datasets associated with the black-box statistical test suite applied to the TOE’s random outputs, in accordance with [SP 800-90B]. These tests serve as a general sanity check and complement the model-based analysis performed in other evaluation tasks. 251. The documentation shall specify the conditions under which each dataset was generated, covering the declared operational environment. It shall describe how the tests were executed, the tools or scripts used, and the configuration parameters. The statistical testing evidence shall include, at minimum: a table with the numerical results for each test or estimator, the full datasets to which the tests were applied, a description of the test procedures, the software testing environment used, and proof that the dataset was captured from the correct output of the NPTRNG. 252. To support the credibility of the results, the vendor shall perform a witnessing session for the tester, demonstrating the data collection process used for black- box statistical testing. This session shall confirm that the datasets were collected under the declared operational conditions and correspond to the correct output of random numbers from the TOE. 253. In particular, this input shall include the concrete evidence necessary to fulfill the requirements established in [NPTRNG.09] and its associated specific notes.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.3 INPUTS. It supports [[I_TEST_NP]].

## Relations
- Parent: [[4.3_INPUTS|4.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_TEST_NP]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_TEST_NP]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_TEST_NP]]

## Incoming edges
- [[I_TEST_NP]] -> `evidenced_by`
- [[4.3_INPUTS|4.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
