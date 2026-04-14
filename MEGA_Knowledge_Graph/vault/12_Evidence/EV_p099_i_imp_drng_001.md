---
id: evidence-input-i-imp-drng
title: EV_p099_i_imp_drng_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 99
page_end: 99
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.3 INPUTS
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
  - I_IMP_DRNG
---

# EV_p099_i_imp_drng_001

## Evidence text
I_IMP_DRNG: DRNG Implementation Evidence 282. Within this input, the vendor shall include the complete implementation artifacts of the TOE, such as source code, configuration files, and any supporting libraries or build scripts. The materials provided must represent the exact version of the DRNG deployed in the TOE, allowing for a direct inspection of its algorithmic structure, state management, entropy injection mechanisms, and cryptographic primitives. 283. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [DRNG.06], [DRNG.11], [DRNG.12], [DRNG.13] and their associated specific notes.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.3 INPUTS. It supports [[I_IMP_DRNG]].

## Relations
- Parent: [[5.3_INPUTS|5.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_IMP_DRNG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_IMP_DRNG]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_IMP_DRNG]]

## Incoming edges
- [[I_IMP_DRNG]] -> `evidenced_by`
- [[5.3_INPUTS|5.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
