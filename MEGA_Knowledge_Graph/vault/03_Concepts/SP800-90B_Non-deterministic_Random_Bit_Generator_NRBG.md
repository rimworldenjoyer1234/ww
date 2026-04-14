---
id: sp90b-concept-non-deterministic-random-bit-generator-nrbg
title: Non-deterministic Random Bit Generator (NRBG)
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: null
page_end: null
section_refs:
  - Glossary
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Non-deterministic Random Bit Generator (NRBG)

## Definition
An RBG that always has access to an entropy source and (when working properly) produces outputs that have full entropy (see SP 800-90C). Also called a true random bit (or number) generator (Contrast with a DRBG). Non-physical nondeterministic random bit generator An entropy source that does not use dedicated hardware but uses system resources (RAM content, thread number etc.) or the interaction of the user (time between keystrokes etc.).

## Role in Source Document
This concept is grounded in SP 800-90B and traced to Glossary.

## Relations
- Parent: [[SP800-90B_Glossary|Glossary]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p001_non_deterministic_random_bit_generator_nrbg_001]]

## Evidence
- Pages None to None: An RBG that always has access to an entropy source and (when working properly) produces outputs that have full entropy (see SP 800-90C). Also called a true random bit (or number) generator (Contrast with a DRBG). Non-physical nondeterministic random bit generator An entropy source that does not use dedicated hardware but uses system resources (RAM content, thread number etc.) or the interaction of the user (time between keystrokes etc.).
- Evidence notes: [[EV_sp80090b_p001_non_deterministic_random_bit_generator_nrbg_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_sp80090b_p001_non_deterministic_random_bit_generator_nrbg_001]]
- `part_of` -> [[SP800-90B_Glossary|Glossary]]

## Incoming edges
- [[SP800-90B_Glossary|Glossary]] -> `has_glossary_term`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_glossary_term`
- [[EV_sp80090b_p001_non_deterministic_random_bit_generator_nrbg_001]] -> `references`
