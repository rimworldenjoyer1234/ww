---
id: evidence-sp90b-concept-non-deterministic-random-bit-generator-nrbg
title: EV_sp80090b_p001_non_deterministic_random_bit_generator_nrbg_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 1
page_end: 1
section_refs:
  - Glossary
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
  - Non-deterministic Random Bit Generator (NRBG)
---

# EV_sp80090b_p001_non_deterministic_random_bit_generator_nrbg_001

## Evidence text
An RBG that always has access to an entropy source and (when working properly) produces outputs that have full entropy (see SP 800-90C). Also called a true random bit (or number) generator (Contrast with a DRBG). Non-physical nondeterministic random bit generator An entropy source that does not use dedicated hardware but uses system resources (RAM content, thread number etc.) or the interaction of the user (time between keystrokes etc.).

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to Glossary. It supports [[SP800-90B_Non-deterministic_Random_Bit_Generator_NRBG|Non-deterministic Random Bit Generator (NRBG)]].

## Relations
- Parent: [[SP800-90B_Glossary|Glossary]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_Non-deterministic_Random_Bit_Generator_NRBG|Non-deterministic Random Bit Generator (NRBG)]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_Non-deterministic_Random_Bit_Generator_NRBG|Non-deterministic Random Bit Generator (NRBG)]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_Non-deterministic_Random_Bit_Generator_NRBG|Non-deterministic Random Bit Generator (NRBG)]]

## Incoming edges
- [[SP800-90B_Non-deterministic_Random_Bit_Generator_NRBG|Non-deterministic Random Bit Generator (NRBG)]] -> `evidenced_by`
- [[SP800-90B_Glossary|Glossary]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
