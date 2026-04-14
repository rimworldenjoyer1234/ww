---
id: evidence-sp90a-section-8-6-6-entropy-input-and-seed-privacy
title: EV_90A_p028_8_6_6_entropy_input_and_seed_privacy_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 28
page_end: 28
section_refs:
  - 8.6.6 Entropy Input and Seed Privacy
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
  - 8.6.6 Entropy Input and Seed Privacy
---

# EV_90A_p028_8_6_6_entropy_input_and_seed_privacy_001

## Evidence text
8.6.6 Entropy Input and Seed Privacy

The entropy input and the resulting seed shall be handled in a manner that is consistent with the security required for the data protected by the consuming application. For example, if the DRBG is used to generate keys, then the entropy inputs and seeds used to generate the keys shall (at a minimum) be protected at the same security strength as the keys. The security of the DRBG depends on the secrecy of the entropy input. For this reason, the entropy input shall be treated as a critical security parameter (CSP) during cryptographic module validation. The entropy input for the DRBG function requiring the entropy input shall be obtained either from within the cryptographic module containing that function or from another cryptographic module and transported to the DRBG function's cryptographic module via a secure channel.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 8.6.6 Entropy Input and Seed Privacy. It supports [[8.6.6_Entropy_Input_and_Seed_Privacy|8.6.6 Entropy Input and Seed Privacy]].

## Relations
- Parent: [[8.6.6_Entropy_Input_and_Seed_Privacy|8.6.6 Entropy Input and Seed Privacy]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[8.6.6_Entropy_Input_and_Seed_Privacy|8.6.6 Entropy Input and Seed Privacy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[8.6.6_Entropy_Input_and_Seed_Privacy|8.6.6 Entropy Input and Seed Privacy]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[8.6.6_Entropy_Input_and_Seed_Privacy|8.6.6 Entropy Input and Seed Privacy]]

## Incoming edges
- [[8.6.6_Entropy_Input_and_Seed_Privacy|8.6.6 Entropy Input and Seed Privacy]] -> `evidenced_by`
- [[8.6.6_Entropy_Input_and_Seed_Privacy|8.6.6 Entropy Input and Seed Privacy]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
