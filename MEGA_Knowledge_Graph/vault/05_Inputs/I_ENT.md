---
id: input-i-ent
title: I_ENT
type: input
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
  - input
  - uncertain
status: uncertain
needs_review: true
explicit_relations_verified: false
owner_class: CCN-NPTRNG
extraction_confidence: medium
---

# I_ENT

## Input description
architecture is correctly instantiated in the actual implementation and that no undocumented deviations exist. 241. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [NPTRNG.01], [NPTRNG.02], [NPTRNG.03] and their associated specific notes. I_ENT_NP: Entropy Justification and Heuristic Analysis for NPTRNGs 242. This input shall include the complete evidence used to justify the entropy content of the NPTRNG, structured into two parts. First, it shall provide a structured heuristic analysis for each non-physical noise source used by the TOE. Second, it shall include the derivation and justification of the min-entropy per bit of the internal random numbers, taking into account the compression effect of the DRNG post-processing component. 243. The heuristic analysis shall clearly identify the source of unpredictability in each noise source, define the operational conditions required for its correct behavior, and argue—using system-level or architectural reasoning—why an external adversary cannot significantly degrade the entropy provided. A conservative estimated value for the min-entropy per raw random number bit shall be derived from this analysis and be supported by empirical validation. 244. Additionally, this input shall provide the justification that the internal random numbers achieve an explicit estimated min-entropy per bit of at least 0.98. To support this, the vendor shall use the heuristic entropy estimates of the noise sources and demonstrate, based on the theoretical results of random mappings described in [FCRNG], that the DRNG post-processing achieves effective compression up to the claimed entropy level. 245. In particular, this input shall include the concrete evidence necessary to fulfill the requirements established in [NPTRNG.04], [NPTRNG.05], and their associated specific notes. I_HEALTH_NP: Health Testing Evidence for NPTRNGs 246. This input shall include the documentation and evidence required to demonstrate that the NPTRNG implements effective Health Testing mechanisms. It shall describe the continuous tests used to monitor the quality of the raw random numbers during operation and detect entropy degradation or catastrophic failures. These tests shall follow the principles and statistical foundations established in [SP 800-90B], including either the Repetition Count Test and the Adaptive Proportion Test, or properly justified substitutes. The documentation shall detail how the failure thresholds are selected and how the statistical performance of the tests (e.g., false alarm and silent failure probabilities) is aligned with the operational characteristics of the TOE. 247. The input shall also describe the Start-Up Test, which must ensure that entropy- producing components function correctly before generating internal random numbers. It shall show that no internal output is allowed until the test is successfully passed and that the test covers the required number of samples.

## Role in Source Document
This input is grounded in MEGA. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]], [[CCN-NPTRNG]], [[NPTRNG.05]]
- Inputs: [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]], [[NPTRNG.05]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p079_i_ent_001]]

## Evidence
- Pages 79 to 79: architecture is correctly instantiated in the actual implementation and that no undocumented deviations exist. 241. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [NPTRNG.01], [NPTRNG.02], [NPTRNG.03] and their associated specific notes. I_ENT_NP: Entropy Justification and Heuristic Analysis for NPTRNGs 242. This input shall include the complete evidence used to justify the entropy content of the NPTRNG, structured into two parts. First, it shall provide a structured heuristic analysis for each non-physical noise source use...
- Evidence notes: [[EV_p079_i_ent_001]]

## Notes
- Status: `uncertain`
- Needs review: `true`
- Explicit relations verified: `false`

## Outgoing edges
- `evidenced_by` -> [[EV_p079_i_ent_001]]

## Incoming edges
- [[CCN-NPTRNG]] -> `has_input`
- [[EV_p079_i_ent_001]] -> `references`
- [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]] -> `requires_input`
- [[NPTRNG.05]] -> `requires_input`
