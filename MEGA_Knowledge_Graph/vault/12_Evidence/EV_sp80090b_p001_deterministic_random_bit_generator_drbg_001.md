---
id: evidence-sp90b-concept-deterministic-random-bit-generator-drbg
title: EV_sp80090b_p001_deterministic_random_bit_generator_drbg_001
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
  - Deterministic Random Bit Generator (DRBG)
---

# EV_sp80090b_p001_deterministic_random_bit_generator_drbg_001

## Evidence text
An RBG that includes a DRBG mechanism and (at least initially) has access to a source of entropy input. The DRBG produces a sequence of bits from a secret initial value called a seed, along with other possible inputs. A DRBG is often called a Pseudorandom Number (or Bit) Generator.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to Glossary. It supports [[SP800-90B_Deterministic_Random_Bit_Generator_DRBG|Deterministic Random Bit Generator (DRBG)]].

## Relations
- Parent: [[SP800-90B_Glossary|Glossary]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_Deterministic_Random_Bit_Generator_DRBG|Deterministic Random Bit Generator (DRBG)]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_Deterministic_Random_Bit_Generator_DRBG|Deterministic Random Bit Generator (DRBG)]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_Deterministic_Random_Bit_Generator_DRBG|Deterministic Random Bit Generator (DRBG)]]

## Incoming edges
- [[SP800-90B_Deterministic_Random_Bit_Generator_DRBG|Deterministic Random Bit Generator (DRBG)]] -> `evidenced_by`
- [[SP800-90B_Glossary|Glossary]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
