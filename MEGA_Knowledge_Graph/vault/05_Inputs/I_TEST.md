---
id: input-i-test
title: I_TEST
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 31
page_end: 31
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.3 INPUTS
requirement_ids:
  - PTRNG.16
  - PTRNG.17
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Black-Box Testing Evidence
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# I_TEST

## Input description
I_TEST: Black-Box Testing Evidence 179. This input shall contain the results and datasets associated with the black-box statistical test suites applied to the TOE’s random outputs, in accordance with [SP 800-90B] and AIS-31. These tests serve as a general sanity check and complement the model-based analysis performed in other evaluation tasks. 180. The documentation shall specify the operational conditions under which each dataset was generated, covering the entire admissible range of environmental conditions. It shall describe how the tests were executed, the tools or scripts used, and the configuration parameters. The statistical testing evidence shall include, at minimum: a table with the numerical results for each test or estimator, the full datasets to which the tests were applied, a description of the test procedures, the software testing environment used, and proof that the dataset was captured from the correct output of the TRNG. 181. To support the credibility of the results, the vendor shall perform a witnessing session for the tester, demonstrating the data collection process used for black- box statistical testing. This session shall confirm that the datasets were collected under the admissible range of environmental conditions and correspond to the correct output of random numbers from the TOE. 182. In particular, this input shall include the concrete evidence necessary to fulfill the requirements established in [PTRNG.16], [PTRNG.17], and their associated specific notes.

## Role in Source Document
This input is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[CCN-HPTRNG]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: [[PTRNG.16]], [[PTRNG.17]]
- Required by: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-HPTRNG]], [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]], [[CCN-PTRNG-BLACKBOX_AIS31|CCN-PTRNG-BLACKBOX/AIS31]], [[CCN-PTRNG]], [[HPTRNG.02]], [[PTRNG.16]], [[PTRNG.17]]
- Inputs: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]], [[CCN-PTRNG-BLACKBOX_AIS31|CCN-PTRNG-BLACKBOX/AIS31]], [[HPTRNG.02]], [[PTRNG.16]], [[PTRNG.17]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p031_i_test_001]]

## Evidence
- Pages 31 to 31: I_TEST: Black-Box Testing Evidence 179. This input shall contain the results and datasets associated with the black-box statistical test suites applied to the TOE’s random outputs, in accordance with [SP 800-90B] and AIS-31. These tests serve as a general sanity check and complement the model-based analysis performed in other evaluation tasks. 180. The documentation shall specify the operational conditions under which each dataset was generated, covering the entire admissible range of environmental conditions. It shall describe how the tests were executed, the tools or scripts used, and the...
- Evidence notes: [[EV_p031_i_test_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p031_i_test_001]]
- `supports` -> [[PTRNG.16]]
- `supports` -> [[PTRNG.17]]

## Incoming edges
- [[CCN-HPTRNG]] -> `has_input`
- [[CCN-PTRNG]] -> `has_input`
- [[EV_p031_i_test_001]] -> `references`
- [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]] -> `requires_input`
- [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]] -> `requires_input`
- [[CCN-PTRNG-BLACKBOX_AIS31|CCN-PTRNG-BLACKBOX/AIS31]] -> `requires_input`
- [[HPTRNG.02]] -> `requires_input`
- [[PTRNG.16]] -> `requires_input`
- [[PTRNG.17]] -> `requires_input`
