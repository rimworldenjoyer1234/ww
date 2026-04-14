---
id: evidence-sp90b-section-5-1-11-compression-test-statistic
title: EV_sp80090b_p043_5_1_11_compression_test_statistic_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 43
page_end: 43
section_refs:
  - 5.1.11 Compression Test Statistic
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
  - 5.1.11 Compression Test Statistic
---

# EV_sp80090b_p043_5_1_11_compression_test_statistic_001

## Evidence text
5.1.11 Compression Test Statistic

General-purpose compression algorithms are well adapted for removing redundancy in a character string, particularly involving commonly recurring subsequences of characters. The compression test statistic for the input data is the length of that data subset after the samples are encoded into a character string and processed by a general-purpose compression algorithm. The compression test statistic is computed as follows:

1. Encode the input data as a character string containing a list of values separated by a single space, e.g., “S = (144, 21, 139, 0, 0, 15)” becomes “144 21 139 0 0 15”. 2. Compress the character string with the bzip2 compression algorithm provided in [BZ2]. 3. T is the length of the compressed string, in bytes. Handling binary data: The test can be applied directly to binary data, with no conversion required.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.1.11 Compression Test Statistic. It supports [[SP800-90B_5.1.11_Compression_Test_Statistic|5.1.11 Compression Test Statistic]].

## Relations
- Parent: [[SP800-90B_5.1.11_Compression_Test_Statistic|5.1.11 Compression Test Statistic]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.1.11_Compression_Test_Statistic|5.1.11 Compression Test Statistic]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.1.11_Compression_Test_Statistic|5.1.11 Compression Test Statistic]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.1.11_Compression_Test_Statistic|5.1.11 Compression Test Statistic]]

## Incoming edges
- [[SP800-90B_5.1.11_Compression_Test_Statistic|5.1.11 Compression Test Statistic]] -> `evidenced_by`
- [[SP800-90B_5.1.11_Compression_Test_Statistic|5.1.11 Compression Test Statistic]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
