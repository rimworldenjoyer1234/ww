---
id: evidence-sp90b-section-3-1-4-1-constructing-restart-data
title: EV_sp80090b_p021_3_1_4_1_constructing_restart_data_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 21
page_end: 21
section_refs:
  - 3.1.4.1 Constructing Restart Data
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
  - 3.1.4.1 Constructing Restart Data
---

# EV_sp80090b_p021_3_1_4_1_constructing_restart_data_001

## Evidence text
3.1.4.1 Constructing Restart Data

To construct restart data, the entropy source shall be restarted r = 1000 times; for each restart, c = 1000 consecutive samples shall be collected directly from the noise source. The collection of the data shall be done as soon as the entropy source is ready to produce outputs for real-world use (e.g., after start-up tests). Note that an entropy source, in its real-world use and during restart testing, may inhibit outputs for a time immediately after restarting in order to allow any transient weak behavior to pass. The output samples are stored in an r by c matrix M, where M[i][j] represents the jth sample from the ith restart.

Two datasets are constructed using the matrix M:

- The row dataset is constructed by concatenating the rows of the matrix M, i.e., the row dataset is M[1][1] ||…|| M[1][c] || M[2][1] ||…|| M[2][c] || … || M[r][1] ||…|| M[r][c]. - The column dataset is constructed by concatenating the columns of the matrix M, i.e., the column dataset is M[1][1] ||…|| M[r][1] || M[1][2] ||…|| M[r][2] || …|| M[1][c] ||…|| M[r][c].

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1.4.1 Constructing Restart Data. It supports [[SP800-90B_3.1.4.1_Constructing_Restart_Data|3.1.4.1 Constructing Restart Data]].

## Relations
- Parent: [[SP800-90B_3.1.4.1_Constructing_Restart_Data|3.1.4.1 Constructing Restart Data]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.4.1_Constructing_Restart_Data|3.1.4.1 Constructing Restart Data]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1.4.1_Constructing_Restart_Data|3.1.4.1 Constructing Restart Data]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1.4.1_Constructing_Restart_Data|3.1.4.1 Constructing Restart Data]]

## Incoming edges
- [[SP800-90B_3.1.4.1_Constructing_Restart_Data|3.1.4.1 Constructing Restart Data]] -> `evidenced_by`
- [[SP800-90B_3.1.4.1_Constructing_Restart_Data|3.1.4.1 Constructing Restart Data]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
