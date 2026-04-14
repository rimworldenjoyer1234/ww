---
id: evidence-section-2-4-1-2-2-digital-stochastic-model
title: EV_p041_2_4_1_2_2_digital_stochastic_model_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 41
page_end: 44
section_refs:
  - 2.4.1.2.2 Digital Stochastic Model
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
  - 2.4.1.2.2 Digital Stochastic Model
---

# EV_p041_2_4_1_2_2_digital_stochastic_model_001

## Evidence text
2.4.1.2.2 Digital Stochastic Model - The TOE shall [PTRNG.04] generate raw random numbers that can be interpreted as realizations of a (time-local) stationary stochastic process, modeled by a Digital Stochastic Model 𝐷𝐷(𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 , 𝑞𝑞1 , … , 𝑞𝑞𝑚𝑚 ), which follows the specific notes listed in the table below:

Digital Stochastic Model CCN Class Notes Note 11 Note 12 CCN-PTRNG Note 13 Note 14 Note 15

Table 4. Digital Stochastic Model – Notes

Note 11 [Digitization Function]

The digitization function defining the operation of the digitizer component of the noise source shall be mathematically described in a way which conforms to the following general formal definition: Let, - {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 be the stochastic process defined in the Analog Stochastic Model, with �� ∈ �. (𝑘𝑘) - 𝑋𝑋𝑖𝑖 ≔ �𝑋𝑋𝑡𝑡𝑖𝑖 , 𝑋𝑋𝑡𝑡𝑖𝑖−1 , … , 𝑋𝑋𝑡𝑡𝑖𝑖−𝑘𝑘 � ∈ 𝑉𝑉 𝑘𝑘+1 be a tuple of consecutive values from the Analog Stochastic Process. Then, the digitization function is defined as: 𝑓𝑓dig : 𝑉𝑉 𝑘𝑘+1 × 𝒬𝒬 → ℛ Note 11 [Digitization Function] so that, (𝑘𝑘) 𝑅𝑅𝑖𝑖 = 𝑓𝑓dig �𝑋𝑋𝑖𝑖 , {𝑞𝑞𝑗𝑗 }� where: - The “design parameters”, {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 ⊆ 𝒬𝒬 , are related to the concrete design of the noise source (e.g., sampling rates, comparator thresholds, digitizer resolution) and shall: o Be adjustable in the design phase of the noise source. o Not be manipulable by the attacker. - 𝑅𝑅𝑖𝑖 ∈ ℛ are the raw random numbers, and ℛ is the raw random number alphabet (raw random numbers can consist of single bits, ℓ- bit vectors, or even integers). All the listed elements shall be clearly identified and defined.

Note 12 [Digital Stochastic Model Definition]

The Digital Stochastic Model shall be defined as the composition of the Analog Stochastic Model (see Note 9) and the digitization function (see Note 11) and models the raw random numbers generation process. Formally: (𝑘𝑘) 𝐷𝐷(𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 , 𝑞𝑞1 , … , 𝑞𝑞𝑚𝑚 ) ≔ {𝑅𝑅𝑖𝑖 }𝑖𝑖∈𝑁𝑁 with 𝑅𝑅𝑖𝑖 = 𝑓𝑓dig �𝑋𝑋𝑖𝑖 , {𝑞𝑞𝑗𝑗 }� The Digital Stochastic Model shall model the sequence of raw random numb

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.2.2 Digital Stochastic Model. It supports [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]].

## Relations
- Parent: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]]

## Incoming edges
- [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]] -> `evidenced_by`
- [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
