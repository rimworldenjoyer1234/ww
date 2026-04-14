---
id: input-i-test-np
title: I_TEST_NP
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 80
page_end: 80
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.3 INPUTS
requirement_ids:
  - NPTRNG.09
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Black-Box Testing Evidence for NPTRNGs
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# I_TEST_NP

## Input description
I_TEST_NP: Black-Box Testing Evidence for NPTRNGs 250. This input shall contain the results and datasets associated with the black-box statistical test suite applied to the TOE’s random outputs, in accordance with [SP 800-90B]. These tests serve as a general sanity check and complement the model-based analysis performed in other evaluation tasks. 251. The documentation shall specify the conditions under which each dataset was generated, covering the declared operational environment. It shall describe how the tests were executed, the tools or scripts used, and the configuration parameters. The statistical testing evidence shall include, at minimum: a table with the numerical results for each test or estimator, the full datasets to which the tests were applied, a description of the test procedures, the software testing environment used, and proof that the dataset was captured from the correct output of the NPTRNG. 252. To support the credibility of the results, the vendor shall perform a witnessing session for the tester, demonstrating the data collection process used for black- box statistical testing. This session shall confirm that the datasets were collected under the declared operational conditions and correspond to the correct output of random numbers from the TOE. 253. In particular, this input shall include the concrete evidence necessary to fulfill the requirements established in [NPTRNG.09] and its associated specific notes.

## Role in Source Document
This input is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.3 INPUTS. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: [[NPTRNG.09]]
- Required by: [[CCN-NPTRNG]]
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p080_i_test_np_001]]

## Evidence
- Pages 80 to 80: I_TEST_NP: Black-Box Testing Evidence for NPTRNGs 250. This input shall contain the results and datasets associated with the black-box statistical test suite applied to the TOE’s random outputs, in accordance with [SP 800-90B]. These tests serve as a general sanity check and complement the model-based analysis performed in other evaluation tasks. 251. The documentation shall specify the conditions under which each dataset was generated, covering the declared operational environment. It shall describe how the tests were executed, the tools or scripts used, and the configuration parameters. T...
- Evidence notes: [[EV_p080_i_test_np_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p080_i_test_np_001]]
- `supports` -> [[NPTRNG.09]]

## Incoming edges
- [[CCN-NPTRNG]] -> `has_input`
- [[EV_p080_i_test_np_001]] -> `references`
