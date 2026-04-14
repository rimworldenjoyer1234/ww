---
id: evidence-input-i-ent
title: EV_p079_i_ent_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 79
page_end: 79
section_refs: []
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
extraction_confidence: medium
referenced_entities:
  - I_ENT
---

# EV_p079_i_ent_001

## Evidence text
architecture is correctly instantiated in the actual implementation and that no undocumented deviations exist. 241. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [NPTRNG.01], [NPTRNG.02], [NPTRNG.03] and their associated specific notes. I_ENT_NP: Entropy Justification and Heuristic Analysis for NPTRNGs 242. This input shall include the complete evidence used to justify the entropy content of the NPTRNG, structured into two parts. First, it shall provide a structured heuristic analysis for each non-physical noise source used by the TOE. Second, it shall include the derivation and justification of the min-entropy per bit of the internal random numbers, taking into account the compression effect of the DRNG post-processing component. 243. The heuristic analysis shall clearly identify the source of unpredictability in each noise source, define the operational conditions required for its correct behavior, and argue—using system-level or architectural reasoning—why an external adversary cannot significantly degrade the entropy provided. A conservative estimated value for the min-entropy per raw random number bit shall be derived from this analysis and be supported by empirical validation. 244. Additionally, this input shall provide the justification that the internal random numbers achieve an explicit estimated min-entropy per bit of at least 0.98. To support this, the vendor shall use the heuristic entropy estimates of the noise sources and demonstrate, based on the theoretical results of random mappings described in [FCRNG], that the DRNG post-processing achieves effective compression up to the claimed entropy level. 245. In particular, this input shall include the concrete evidence necessary to fulfill the requirements established in [NPTRNG.04], [NPTRNG.05], and their associated specific notes. I_HEALTH_NP: Health Testing Evidence for NPTRNGs 246. This input shall include the documentation and eviden

## Role in Source Document
This evidence chunk is grounded in MEGA. It supports [[I_ENT]].

## Relations
- Parent: [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_ENT]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_ENT]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_ENT]]

## Incoming edges
- [[I_ENT]] -> `evidenced_by`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
