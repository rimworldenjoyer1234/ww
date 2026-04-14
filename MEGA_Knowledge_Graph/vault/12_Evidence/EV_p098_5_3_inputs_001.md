---
id: evidence-section-5-3-inputs
title: EV_p098_5_3_inputs_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 98
page_end: 99
section_refs:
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
  - 5.3 INPUTS
---

# EV_p098_5_3_inputs_001

## Evidence text
5.3 INPUTS 274. In order to simplify the revision of the documentation and reduce the evaluation effort, this section defines the set of Inputs that the vendor shall provide for the evaluation of a Deterministic Random Number Generator (DRNG) according to the present methodology. 275. For the evaluation of the CCN-DRNG functionality class, apart from the actual implementation evidence (I_IMP_DRNG), two different main inputs shall be provided depending on the DRNG scheme implemented by the TOE: - If the DRNG is based on the standardized Hash_DRBG or HMAC_DRBG constructions from [SP 800-90A], the vendor shall provide I_90A. - In any other case, the vendor shall provide I_VQ_DRNG. 276. Given the challenges associated with evaluating DRNGs, the tester may request additional evidence. In such cases, the vendor shall supply these supplementary materials. I_VQ_DRNG: DRNG Vendor Questionnaire 277. The vendor shall provide this input in case the DRNG is based on a generic scheme not compliant with the standardized Hash_DRBG or HMAC_DRBG constructions from [SP 800-90A] 278. This input consists of a Vendor Questionnaire (VQ), which contains the vendor’s answers to a structured set of questions provided by the laboratory. These questions are designed to extract all relevant information required to evaluate generic DRNG designs, with a focus on the formal justification of the AIS-20 security properties from [FCRNG]. 279. All in all, this input contains all the evidence related to the DRNG’s algorithmic design, formal model, entropy acquisition, seeding and reseeding procedures, and security properties. I_90A: SP 800-90A Vendor Questionnaire 280. The vendor shall provide this input in case the DRNG is based on the standardized Hash_DRBG or HMAC_DRBG constructions from [SP 800-90A] 281. This input also consists of a Vendor Questionnaire (VQ), based on a structured template provided by the laboratory. It is specifically intended for DRNGs based on the standardized Hash_DRBG or HMAC

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.3 INPUTS. It supports [[5.3_INPUTS|5.3 INPUTS]].

## Relations
- Parent: [[5.3_INPUTS|5.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.3_INPUTS|5.3 INPUTS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.3_INPUTS|5.3 INPUTS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.3_INPUTS|5.3 INPUTS]]

## Incoming edges
- [[5.3_INPUTS|5.3 INPUTS]] -> `evidenced_by`
- [[5.3_INPUTS|5.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
