---
id: req-ptrng-10
title: PTRNG.10
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 53
page_end: 55
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.4 POST-PROCESSING EVALUATION
  - 2.4.1.4.1 Internal Random Numbers Entropy
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-CONDITIONING/InternalEntropy
note_ids:
  - Note 27
  - Note 28
  - Note 29
  - Note 30
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# PTRNG.10

## Normative text
- The TOE shall [PTRNG.10]: - Generate internal numbers that can be interpreted as realizations of random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 .for which the min-entropy per internal random number bit, ℎ𝑖𝑖𝑖𝑖𝑖𝑖 , shall be greater than or equal to 0.98. - Comply with the following specific notes listed in the table below:

Internal Random Numbers Entropy CCN Class Notes Note 27 Note 28 CCN-PTRNG Note 29 Note 30

Table 10. Internal Random Numbers Entropy – Notes

Note 27 [PTG.2.2]

If the random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 are binary-valued, it shall be 𝑃𝑃𝑃𝑃�𝑌𝑌𝑗𝑗 = 1� ∈ (0.493, 0.507). If the random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 assume binary vectors, this condition shall be met by the projections onto the particular bits.

Note 28 [Post-Processing Types]

To verify the above-mentioned requirements ([PTRNG.10] and Note 27) the effect of the post-processing function (applied to the raw random numbers) on the entropy of the internal random numbers shall be justified. The post-processing function shall be algorithmically defined and belong to one of the following types: - No post-processing: this requires that the raw random numbers have 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 enough min-entropy (ℎ𝑟𝑟𝑟𝑟𝑟𝑟 ≥ 0.98) In this case, the post-processing shall be defined as the identity function. - Algorithmic post-processing: in this case, the post-processing function can be defined as a simple mapping such as XORing consecutive raw random numbers. - Cryptographic post-processing. A demonstration that ℎ𝑖𝑖𝑖𝑖𝑖𝑖 ≥ 0.98 shall be provided. If the raw random numbers already provide sufficient entropy, it suffices to show that the post- processing function does not decrease it. Note 28 [Post-Processing Types] Note: The post-processing function can be defined as a composition of several post-processing steps. In that case, each step shall be analyzed on its own.

Note 29 [Algorithmic Post-Processing]

If the TOE implements an algorithmic post-processing function, it shall be tailored to the Digital Stochastic Model. This implies that a mathematical justification - consistent with the Digital Stochastic Mode – shall be provided to demonstrate compliance to the requirements defined in [PTRNG.10] and Note 27. Furthermore, statistical evidence shall be provided to support the above- mentioned. Note1: A stochastic model for the internal random numbers can be provided to support this requirement. Note2: Section 5.1 from [FCRNG] provides examples of algorithmic post- processing functions, as well as related justifications.

Note 30 [Cryptographic Post-Processing]

If the TOE implements a cryptographic post-processing function, the justification and evaluation effort is significantly reduced: - The requirement stated in Note 27 shall be justified based on distributional assumptions derived from the widely recognized cryptographic assumptions in relation with the employed construction. For example, this applies when the employed cryptographic construction can be modeled as a pseudorandom function (PRF) under standard assumptions. - To demonstrate the effect of the cryptographic post-processing function on the entropy of the internal random numbers (requirement [PTRNG.10]), the method described in [SP 800-90B], Section 3.1.5 shall be applied considering the following: o The narrowest internal width, 𝑛𝑛𝑛𝑛, of the post-processing function shall be defined and justified based on the employed cryptographic construction. o The min-entropy per internal random number bit, shall be estimated as: Note 30 [Cryptographic Post-Processing] ℎ𝑜𝑜𝑜𝑜𝑜𝑜 ℎ𝑖𝑖𝑖𝑖𝑖𝑖 = 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 where ℎ𝑜𝑜𝑜𝑜𝑜𝑜 is the min-entropy of the output as computed by the Output_Entropy() function defined in [SP 800-90B], and 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 is the bit length of the internal random numbers, as defined in the same specification. In any case, the above-mentioned methods can be applied provided that the cryptographic construction can be successfully evaluated under the [CCN- MEMeC] evaluation framework. Note: The tester shall accept that the post-processing function qualifies as cryptographic. For instance, constructions such as LFSRs shall not be considered cryptographic.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.4 POST-PROCESSING EVALUATION, 2.4.1.4.1 Internal Random Numbers Entropy. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]], [[CCN-PTRNG-CONDITIONING]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]], [[CCN-PTRNG-CONDITIONING]], [[CCN-PTRNG]], [[I_IRN]]
- Inputs: [[I_IRN]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]]
- Standards: None recorded.
- Evidence: [[EV_p053_ptrng_10_001]]

## Evidence
- Pages 53 to 55: - The TOE shall [PTRNG.10]: - Generate internal numbers that can be interpreted as realizations of random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 .for which the min-entropy per internal random number bit, ℎ𝑖𝑖𝑖𝑖𝑖𝑖 , shall be greater than or equal to 0.98. - Comply with the following specific notes listed in the table below: Internal Random Numbers Entropy CCN Class Notes Note 27 Note 28 CCN-PTRNG Note 29 Note 30 Table 10. Internal Random Numbers Entropy – Notes Note 27 [PTG.2.2] If the random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 are binary-valued, it shall be 𝑃𝑃𝑃𝑃�𝑌𝑌𝑗𝑗 = 1� ∈ (0.493, 0.507). If the random variables {𝑌𝑌𝑖𝑖...
- Evidence notes: [[EV_p053_ptrng_10_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_27_PTG.2.2|Note 27 [PTG.2.2]]]
- `constrained_by` -> [[Note_28_Post-Processing_Types|Note 28 [Post-Processing Types]]]
- `constrained_by` -> [[Note_29_Algorithmic_Post-Processing|Note 29 [Algorithmic Post-Processing]]]
- `constrained_by` -> [[Note_30_Cryptographic_Post-Processing|Note 30 [Cryptographic Post-Processing]]]
- `evidenced_by` -> [[EV_p053_ptrng_10_001]]
- `part_of` -> [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]]
- `part_of` -> [[CCN-PTRNG-CONDITIONING]]
- `requires_input` -> [[I_IRN]]
- `validated_by` -> [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]]

## Incoming edges
- [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-CONDITIONING]] -> `has_requirement`
- [[EV_p053_ptrng_10_001]] -> `references`
- [[Table_10_Internal_Random_Numbers_Entropy_Notes|Table 10. Internal Random Numbers Entropy – Notes]] -> `summarizes`
- [[I_IRN]] -> `supports`
- [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]] -> `validates`
