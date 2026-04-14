---
id: note-11
title: "Note 11 [Digitization Function]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 41
page_end: 42
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.2 Digital Stochastic Model
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Digitization Function
  - Note 11
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 11 [Digitization Function]

## Normative note
Note 11 [Digitization Function]

The digitization function defining the operation of the digitizer component of the noise source shall be mathematically described in a way which conforms to the following general formal definition: Let, - {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 be the stochastic process defined in the Analog Stochastic Model, with �� ∈ �. (𝑘𝑘) - 𝑋𝑋𝑖𝑖 ≔ �𝑋𝑋𝑡𝑡𝑖𝑖 , 𝑋𝑋𝑡𝑡𝑖𝑖−1 , … , 𝑋𝑋𝑡𝑡𝑖𝑖−𝑘𝑘 � ∈ 𝑉𝑉 𝑘𝑘+1 be a tuple of consecutive values from the Analog Stochastic Process. Then, the digitization function is defined as: 𝑓𝑓dig : 𝑉𝑉 𝑘𝑘+1 × 𝒬𝒬 → ℛ Note 11 [Digitization Function] so that, (𝑘𝑘) 𝑅𝑅𝑖𝑖 = 𝑓𝑓dig �𝑋𝑋𝑖𝑖 , {𝑞𝑞𝑗𝑗 }� where: - The “design parameters”, {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 ⊆ 𝒬𝒬 , are related to the concrete design of the noise source (e.g., sampling rates, comparator thresholds, digitizer resolution) and shall: o Be adjustable in the design phase of the noise source. o Not be manipulable by the attacker. - 𝑅𝑅𝑖𝑖 ∈ ℛ are the raw random numbers, and ℛ is the raw random number alphabet (raw random numbers can consist of single bits, ℓ- bit vectors, or even integers). All the listed elements shall be clearly identified and defined.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.2 Digital Stochastic Model.

## Relations
- Parent: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]], [[CCN-PTRNG]], [[CCN-PTRNG-MODEL]], [[Table_4_Digital_Stochastic_Model_Notes|Table 4. Digital Stochastic Model – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p041_note_11_digitization_function_001]]

## Evidence
- Pages 41 to 42: Note 11 [Digitization Function] The digitization function defining the operation of the digitizer component of the noise source shall be mathematically described in a way which conforms to the following general formal definition: Let, - {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 be the stochastic process defined in the Analog Stochastic Model, with �� ∈ �. (𝑘𝑘) - 𝑋𝑋𝑖𝑖 ≔ �𝑋𝑋𝑡𝑡𝑖𝑖 , 𝑋𝑋𝑡𝑡𝑖𝑖−1 , … , 𝑋𝑋𝑡𝑡𝑖𝑖−𝑘𝑘 � ∈ 𝑉𝑉 𝑘𝑘+1 be a tuple of consecutive values from the Analog Stochastic Process. Then, the digitization function is defined as: 𝑓𝑓dig : 𝑉𝑉 𝑘𝑘+1 × 𝒬𝒬 → ℛ Note 11 [Digitization Function] so that, (𝑘𝑘) 𝑅𝑅𝑖𝑖 = 𝑓𝑓dig �𝑋𝑋𝑖𝑖 ,...
- Evidence notes: [[EV_p041_note_11_digitization_function_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p041_note_11_digitization_function_001]]
- `part_of` -> [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]]

## Incoming edges
- [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]] -> `constrained_by`
- [[PTRNG.04]] -> `constrained_by`
- [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODEL]] -> `has_note`
- [[Table_4_Digital_Stochastic_Model_Notes|Table 4. Digital Stochastic Model – Notes]] -> `has_note`
- [[EV_p041_note_11_digitization_function_001]] -> `references`
