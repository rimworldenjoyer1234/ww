---
id: open-questions
title: Open Questions
type: dashboard
source_document: MEGA
source_file: mega.pdf
page_start: 1
page_end: 143
section_refs: []
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - dashboard
status: grounded
needs_review: false
explicit_relations_verified: true
---

# Open Questions

## Reported Ambiguities
- Input identifier 'I_ENT' appears inside the NPTRNG internal-entropy test but no explicit input heading was found; it may be a layout-truncated reference to I_ENT_NP.
- EDRNG DRNG-functions evaluation uses the explicit test identifier 'CCN-DRNG-ALGORITHMIC/DRG.3.9' in section 6.4.1.3.9, while Annex A Table 60 lists 'CCN-EDRNG-ALGORITHMIC/DRG.3.9'.
- Whether MEGA forward secrecy should be treated as stronger than or only adjacent to SP 800-90A prediction resistance remains intentionally unresolved.
- Whether MEGA backward secrecy should be treated as stronger than or only adjacent to SP 800-90A backtracking resistance remains intentionally unresolved.
- The MEGA output-function abstraction does not map one-to-one onto a single named SP 800-90A function and is left conservative in the crosswalk.
- The MEGA post-processing component can be instantiated by a DRBG mechanism, but the documents do not justify a global equivalence claim.

## Crosswalk Review
- SP 800-90B -> references -> SP 800-90B Source Document: MEGA cites SP 800-90B; this node links the MEGA standard reference to the ingested SP 800-90B source document.
- SP 800-90A -> references -> SP 800-90A: MEGA cites SP 800-90A; this node links the MEGA standard reference to the ingested SP 800-90A source document.
- I_90A -> references -> SP 800-90A: The MEGA I_90A input is explicitly the vendor questionnaire for SP 800-90A constructions.
- CCN-DRNG -> related_to -> DRBG: MEGA CCN-DRNG evaluates DRBG constructions and explicitly references SP 800-90A mechanisms.
- CCN-EDRNG -> related_to -> DRBG: MEGA CCN-EDRNG extends the DRNG context while still referencing SP 800-90A constructions.
- Seed Material -> related_to -> Seed: MEGA seed material and SP 800-90A seed construction cover the same seeding context without asserting full equivalence.
- Seed Material -> related_to -> Seed Material: Both documents discuss seed material explicitly as the basis for instantiation and reseeding.
- Additional Input -> maps_to -> Additional Input: MEGA additional input is explicitly aligned with the SP 800-90A additional input notion in the DRNG context.
- Forward Secrecy -> related_to -> Prediction Resistance: MEGA forward secrecy and SP 800-90A prediction resistance both concern limiting knowledge of future outputs, but the definitions are not stated as identical.
- Backward Secrecy -> related_to -> Backtracking Resistance: MEGA backward secrecy and SP 800-90A backtracking resistance both concern limiting knowledge of prior outputs, but the definitions are not stated as identical.
- Post-Processing Component -> related_to -> DRBG Mechanism: MEGA post-processing may be implemented by a DRBG mechanism, especially in HPTRNG and NPTRNG designs, without implying universal equivalence.
- State Transition Function -> related_to -> Generate Function: MEGA state transition function is exercised inside SP 800-90A generate and reseed processing, but the documents use different abstractions.
- Output Function -> related_to -> Generate Function: MEGA output function corresponds to the output-producing portion of the SP 800-90A generate function without being defined as the same entity.
- CCN-DRNG-ALGORITHMIC -> maps_to -> SP 800-90A: MEGA DRNG algorithmic evaluation explicitly includes an SP 800-90A compliance review for approved constructions.
- CCN-EDRNG-ALGORITHMIC -> maps_to -> SP 800-90A: MEGA EDRNG algorithmic evaluation explicitly includes an SP 800-90A compliance review for approved constructions.
- Randomness Source -> maps_to -> Entropy source: SP 800-90A randomness source is supplied by an entropy source or RBG and, in the approved entropy-source case, maps to the SP 800-90B entropy-source side of the architecture.
- Entropy Input -> depends_on -> Entropy Source Output: SP 800-90A entropy input is taken from the output of the randomness source; when that source is an SP 800-90B entropy source, this corresponds to the entropy-source output.
- Fresh Entropy -> related_to -> Entropy Source Output: SP 800-90A fresh entropy is provided by an entropy source or live entropy source, which is related to SP 800-90B entropy-source output.
- Hash_df -> related_to -> Vetted Conditioning Component: Hash_df is one of the conditioning constructions aligned with the vetted-conditioning discussion in SP 800-90B.
- Block_Cipher_df -> related_to -> Vetted Conditioning Component: Block_Cipher_df is one of the conditioning constructions aligned with the vetted-conditioning discussion in SP 800-90B.
- Health Testing -> is_distinct_from -> Health Tests: SP 800-90A health testing concerns DRBG assurance and self-tests, whereas SP 800-90B health tests concern entropy-source and noise-source behavior.
- Health Tests -> maps_to -> Health Tests: Both documents define a health-testing component in the entropy/RNG architecture.
- Start-Up Test -> maps_to -> Start-up testing: MEGA Start-Up Test is aligned with SP 800-90B start-up testing, but the procedures are not identical.
- Online Test -> partially_equivalent_to -> Continuous test: MEGA Online Test and SP 800-90B continuous tests both monitor runtime degradation, but they are not defined as identical procedures.
- Total Failure Test -> related_to -> Repetition Count Test: SP 800-90B Repetition Count Test addresses catastrophic failures, which is related to MEGA's Total Failure Test without establishing exact equivalence.
- Raw Random Numbers -> partially_equivalent_to -> Raw data: MEGA raw random numbers correspond to the digitized noise-source output that SP 800-90B calls raw data, but the documents keep different contextual stage terminology.
- Post-Processing Component -> partially_equivalent_to -> Conditioning Component: Both documents describe a deterministic component that processes noise-source output, but MEGA post-processing and SP 800-90B conditioning are not stated as universally identical.
- CCN-PTRNG-BLACKBOX/90B -> maps_to -> 6.2 Non-IID Track: Entropy Estimation for Non-IID Data: MEGA PTRNG 90B black-box testing explicitly invokes SP 800-90B entropy estimators from Section 6.2.
- CCN-PTRNG-BLACKBOX/90B -> maps_to -> 3.1.4 Restart Tests: MEGA PTRNG 90B black-box testing explicitly invokes SP 800-90B restart tests from Section 3.1.4.
- CCN-PTRNG-BLACKBOX -> inspired_by -> 3.1 Validation Process: MEGA black-box validation borrows SP 800-90B validation procedures for entropy estimation and restart testing.
- CCN-NPTRNG-BLACKBOX -> inspired_by -> 3.1 Validation Process: MEGA black-box validation borrows SP 800-90B validation procedures for entropy estimation and restart testing.

## Nodes Marked For Review
- [[I_ENT]]: architecture is correctly instantiated in the actual implementation and that no undocumented deviations exist. 241. In particular, this input shall include the concrete evidence...

## Evidence
- Methodology evidence anchor: [[EV_p008_mega_001]]
