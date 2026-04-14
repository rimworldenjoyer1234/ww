---
id: input-i-ent-np
title: I_ENT_NP
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 79
page_end: 79
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.3 INPUTS
requirement_ids:
  - NPTRNG.04
  - NPTRNG.05
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Entropy Justification and Heuristic Analysis for NPTRNGs
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# I_ENT_NP

## Input description
I_ENT_NP: Entropy Justification and Heuristic Analysis for NPTRNGs 242. This input shall include the complete evidence used to justify the entropy content of the NPTRNG, structured into two parts. First, it shall provide a structured heuristic analysis for each non-physical noise source used by the TOE. Second, it shall include the derivation and justification of the min-entropy per bit of the internal random numbers, taking into account the compression effect of the DRNG post-processing component. 243. The heuristic analysis shall clearly identify the source of unpredictability in each noise source, define the operational conditions required for its correct behavior, and argue—using system-level or architectural reasoning—why an external adversary cannot significantly degrade the entropy provided. A conservative estimated value for the min-entropy per raw random number bit shall be derived from this analysis and be supported by empirical validation. 244. Additionally, this input shall provide the justification that the internal random numbers achieve an explicit estimated min-entropy per bit of at least 0.98. To support this, the vendor shall use the heuristic entropy estimates of the noise sources and demonstrate, based on the theoretical results of random mappings described in [FCRNG], that the DRNG post-processing achieves effective compression up to the claimed entropy level. 245. In particular, this input shall include the concrete evidence necessary to fulfill the requirements established in [NPTRNG.04], [NPTRNG.05], and their associated specific notes.

## Role in Source Document
This input is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.3 INPUTS. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: [[NPTRNG.04]], [[NPTRNG.05]]
- Required by: [[CCN-NPTRNG-ENTROPY_HeuristicAnalysis|CCN-NPTRNG-ENTROPY/HeuristicAnalysis]], [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]], [[CCN-NPTRNG]], [[NPTRNG.04]], [[NPTRNG.05]]
- Inputs: [[CCN-NPTRNG-ENTROPY_HeuristicAnalysis|CCN-NPTRNG-ENTROPY/HeuristicAnalysis]], [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]], [[NPTRNG.04]], [[NPTRNG.05]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p079_i_ent_np_001]]

## Evidence
- Pages 79 to 79: I_ENT_NP: Entropy Justification and Heuristic Analysis for NPTRNGs 242. This input shall include the complete evidence used to justify the entropy content of the NPTRNG, structured into two parts. First, it shall provide a structured heuristic analysis for each non-physical noise source used by the TOE. Second, it shall include the derivation and justification of the min-entropy per bit of the internal random numbers, taking into account the compression effect of the DRNG post-processing component. 243. The heuristic analysis shall clearly identify the source of unpredictability in each noi...
- Evidence notes: [[EV_p079_i_ent_np_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p079_i_ent_np_001]]
- `supports` -> [[NPTRNG.04]]
- `supports` -> [[NPTRNG.05]]

## Incoming edges
- [[CCN-NPTRNG]] -> `has_input`
- [[EV_p079_i_ent_np_001]] -> `references`
- [[CCN-NPTRNG-ENTROPY_HeuristicAnalysis|CCN-NPTRNG-ENTROPY/HeuristicAnalysis]] -> `requires_input`
- [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]] -> `requires_input`
- [[NPTRNG.04]] -> `requires_input`
- [[NPTRNG.05]] -> `requires_input`
