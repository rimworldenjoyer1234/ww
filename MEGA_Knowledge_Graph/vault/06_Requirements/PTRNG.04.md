---
id: req-ptrng-04
title: PTRNG.04
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 41
page_end: 43
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.2 Digital Stochastic Model
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-MODEL/DigitalModel
note_ids:
  - Note 11
  - Note 12
  - Note 13
  - Note 14
  - Note 15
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

# PTRNG.04

## Normative text
- The TOE shall [PTRNG.04] generate raw random numbers that can be interpreted as realizations of a (time-local) stationary stochastic process, modeled by a Digital Stochastic Model 𝐷𝐷(𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 , 𝑞𝑞1 , … , 𝑞𝑞𝑚𝑚 ), which follows the specific notes listed in the table below:

Digital Stochastic Model CCN Class Notes Note 11 Note 12 CCN-PTRNG Note 13 Note 14 Note 15

Table 4. Digital Stochastic Model – Notes

Note 11 [Digitization Function]

The digitization function defining the operation of the digitizer component of the noise source shall be mathematically described in a way which conforms to the following general formal definition: Let, - {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 be the stochastic process defined in the Analog Stochastic Model, with �� ∈ �. (𝑘𝑘) - 𝑋𝑋𝑖𝑖 ≔ �𝑋𝑋𝑡𝑡𝑖𝑖 , 𝑋𝑋𝑡𝑡𝑖𝑖−1 , … , 𝑋𝑋𝑡𝑡𝑖𝑖−𝑘𝑘 � ∈ 𝑉𝑉 𝑘𝑘+1 be a tuple of consecutive values from the Analog Stochastic Process. Then, the digitization function is defined as: 𝑓𝑓dig : 𝑉𝑉 𝑘𝑘+1 × 𝒬𝒬 → ℛ Note 11 [Digitization Function] so that, (𝑘𝑘) 𝑅𝑅𝑖𝑖 = 𝑓𝑓dig �𝑋𝑋𝑖𝑖 , {𝑞𝑞𝑗𝑗 }� where: - The “design parameters”, {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 ⊆ 𝒬𝒬 , are related to the concrete design of the noise source (e.g., sampling rates, comparator thresholds, digitizer resolution) and shall: o Be adjustable in the design phase of the noise source. o Not be manipulable by the attacker. - 𝑅𝑅𝑖𝑖 ∈ ℛ are the raw random numbers, and ℛ is the raw random number alphabet (raw random numbers can consist of single bits, ℓ- bit vectors, or even integers). All the listed elements shall be clearly identified and defined.

Note 12 [Digital Stochastic Model Definition]

The Digital Stochastic Model shall be defined as the composition of the Analog Stochastic Model (see Note 9) and the digitization function (see Note 11) and models the raw random numbers generation process. Formally: (𝑘𝑘) 𝐷𝐷(𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 , 𝑞𝑞1 , … , 𝑞𝑞𝑚𝑚 ) ≔ {𝑅𝑅𝑖𝑖 }𝑖𝑖∈𝑁𝑁 with 𝑅𝑅𝑖𝑖 = 𝑓𝑓dig �𝑋𝑋𝑖𝑖 , {𝑞𝑞𝑗𝑗 }� The Digital Stochastic Model shall model the sequence of raw random numbers as a discrete-time stochastic process, obtained by respecting the formulation of the Analog Stochastic Model—potentially defined over a continuous time domain—and by applying the digitization function as defined.

Note 13 [Auxiliary Processes]

The Digital Stochastic Model – and, in particular, the digitization function – may internally rely on intermediate stochastic processes, beyond the primary physical process {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 , to formally structure the transformation leading to the raw random numbers {𝑅𝑅𝑖𝑖 }𝑖𝑖∈𝑁𝑁 stochastic process. These auxiliary stochastic processes, (e.g., {𝑍𝑍𝑡𝑡 }𝑡𝑡∈𝑇𝑇 , {𝑊𝑊𝑡𝑡 }𝑡𝑡∈𝑇𝑇 ) may not correspond to directly measurable quantities, but may serve to define a logical chain of transformations with clearer formalism and enabling the proper application of probability theory. Note 13 [Auxiliary Processes] In that case, the digitization process could thus be represented as a composition of functions such that: 𝑓𝑓dig = 𝑓𝑓𝑛𝑛 ∘ 𝑓𝑓𝑛𝑛−1 ∘ ⋯ ∘ 𝑓𝑓1 leading to a sequence of stochastic processes: {X𝑡𝑡 } →f1 {W𝑡𝑡 } →f2 {Z𝑡𝑡 } →⋯ → {R 𝑗𝑗 } If employed within the model, any auxiliary stochastic process shall be clearly identified, and its relevant properties shall be clearly stated.

Note 14 [Avoiding Post-Processing]

The digitization process shall not introduce deterministic components beyond the required quantization itself; it shall not include adaptive logic, memory elements, or any form of post-processing (e.g., hash functions, XORs, LFSRs).

Note 15 [PTG.2.1]

The TOE shall generate raw random numbers that can be viewed as realizations of a (time-local) stationary stochastic process 𝑅𝑅1 , 𝑅𝑅2 , … If the raw random numbers are not binary-valued but ℓ-bit vectors, it may be the case that the random variables that describe the random behavior of the ℓ-bit vectors are time-locally stationarily distributed, but not the individual bits. Thus, the Digital Stochastic Model shall ensure this requirement. Note: Time-local stationarity ([FCRNG] specific term) means that the raw (or auxiliary) random variables can be treated as stationary over short time intervals that are large compared to the sample sizes used in evaluation and Online Test, allowing approximate stationarity despite possible long-term non-stationarity.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.2 Digital Stochastic Model. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]], [[CCN-PTRNG-MODEL]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]], [[CCN-PTRNG-MODEL]], [[CCN-PTRNG]], [[I_SM]]
- Inputs: [[I_SM]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]]
- Standards: None recorded.
- Evidence: [[EV_p041_ptrng_04_001]]

## Evidence
- Pages 41 to 43: - The TOE shall [PTRNG.04] generate raw random numbers that can be interpreted as realizations of a (time-local) stationary stochastic process, modeled by a Digital Stochastic Model 𝐷𝐷(𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 , 𝑞𝑞1 , … , 𝑞𝑞𝑚𝑚 ), which follows the specific notes listed in the table below: Digital Stochastic Model CCN Class Notes Note 11 Note 12 CCN-PTRNG Note 13 Note 14 Note 15 Table 4. Digital Stochastic Model – Notes Note 11 [Digitization Function] The digitization function defining the operation of the digitizer component of the noise source shall be mathematically described in a way which conform...
- Evidence notes: [[EV_p041_ptrng_04_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_11_Digitization_Function|Note 11 [Digitization Function]]]
- `constrained_by` -> [[Note_12_Digital_Stochastic_Model_Definition|Note 12 [Digital Stochastic Model Definition]]]
- `constrained_by` -> [[Note_13_Auxiliary_Processes|Note 13 [Auxiliary Processes]]]
- `constrained_by` -> [[Note_14_Avoiding_Post-Processing|Note 14 [Avoiding Post-Processing]]]
- `constrained_by` -> [[Note_15_PTG.2.1|Note 15 [PTG.2.1]]]
- `evidenced_by` -> [[EV_p041_ptrng_04_001]]
- `part_of` -> [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]]
- `part_of` -> [[CCN-PTRNG-MODEL]]
- `requires_input` -> [[I_SM]]
- `validated_by` -> [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]]

## Incoming edges
- [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-MODEL]] -> `has_requirement`
- [[EV_p041_ptrng_04_001]] -> `references`
- [[Table_4_Digital_Stochastic_Model_Notes|Table 4. Digital Stochastic Model – Notes]] -> `summarizes`
- [[I_SM]] -> `supports`
- [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]] -> `validates`
