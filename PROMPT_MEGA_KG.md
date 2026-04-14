# Build a complete Obsidian knowledge graph from the MEGA methodology

You are working inside a local project folder that contains the official MEGA PDF and any scripts you create during the task.

Your goal is to build a **complete, evidence-grounded knowledge graph and Obsidian vault** for the document:

- `mega.pdf` = **Random Generators Evaluation Methodology (MEGA), CCN-STIC 2110, November 2025**

The result must be a usable Obsidian vault that allows a human to:
1. browse the methodology as linked notes,
2. inspect the graph of concepts, classes, components, requirements, tasks, tests, inputs, standards, and relations,
3. trace every important node and edge back to documentary evidence in the PDF,
4. ask questions later over a stable and explicit structure instead of relying on a flat chunk store.

Do not produce a toy example. Build the vault **completely** from the document.

---

## 1. Source of truth and boundaries

### Source of truth
Use **only** the content of `mega.pdf` as the authoritative source.

### No external enrichment
Do **not** use web search.
Do **not** import external ontologies.
Do **not** add domain facts that are not explicitly supported by `mega.pdf`.
You may preserve references to external standards mentioned in the document, but only as they are described inside `mega.pdf`.

### Grounding policy
Every meaningful note, field, and edge must be grounded in explicit evidence from the PDF.
If something is ambiguous, do not invent. Mark it as:
- `status: uncertain`
- `needs_review: true`

---

## 2. High-level objective

Build an Obsidian vault representing MEGA as a **typed knowledge graph**, not just a set of summaries.

The vault must capture, at minimum:

- the methodology itself,
- the five CCN functionality classes,
- all major glossary concepts,
- all components and subcomponents,
- all evaluation inputs,
- all evaluation tasks,
- all evaluation tests,
- all explicit requirement identifiers,
- all important notes identifiers,
- all explicit relationships among classes, components, procedures, properties, tasks, tests, and inputs,
- the links to referenced standards as documentary entities,
- the traceability structure implied by Annex A.

The graph must preserve the distinction between:
- **normative structure**,
- **technical concepts**,
- **evaluation workflow**,
- **evidence extracted from the PDF**.

---

## 3. Required deliverables

Create all of the following.

### A. Obsidian vault
Create a vault folder named:

`MEGA_Knowledge_Graph/`

### B. Markdown notes
Generate linked Markdown notes for all extracted entities.

### C. Graph data exports
Create machine-readable graph exports:
- `graph/nodes.json`
- `graph/edges.json`
- `graph/nodes.csv`
- `graph/edges.csv`

### D. Extraction and build scripts
Create reproducible scripts:
- `scripts/extract_pdf.py`
- `scripts/build_graph.py`
- `scripts/build_obsidian_vault.py`
- `scripts/validate_graph.py`

### E. Build documentation
Create:
- `README.md`
- `BUILD_INSTRUCTIONS.md`
- `ASSUMPTIONS_AND_LIMITATIONS.md`

### F. Summary dashboards inside the vault
Create:
- a methodology overview note,
- a graph schema note,
- a note listing unresolved ambiguities,
- one or more MOC notes for navigation.

---

## 4. Required vault structure

Use exactly this folder structure unless a small deviation is clearly justified:

```text
MEGA_Knowledge_Graph/
├── README.md
├── BUILD_INSTRUCTIONS.md
├── ASSUMPTIONS_AND_LIMITATIONS.md
├── mega.pdf
├── scripts/
│   ├── extract_pdf.py
│   ├── build_graph.py
│   ├── build_obsidian_vault.py
│   └── validate_graph.py
├── data/
│   ├── extracted_text/
│   ├── chunks/
│   ├── evidence/
│   └── intermediate/
├── graph/
│   ├── nodes.json
│   ├── edges.json
│   ├── nodes.csv
│   ├── edges.csv
│   ├── ontology.md
│   └── relation_types.md
└── vault/
    ├── 00_Home/
    │   ├── Home.md
    │   ├── Methodology_Map.md
    │   ├── Graph_Schema.md
    │   ├── Open_Questions.md
    │   └── Navigation_MOC.md
    ├── 01_Methodology/
    ├── 02_Functionality_Classes/
    ├── 03_Concepts/
    ├── 04_Components/
    ├── 05_Inputs/
    ├── 06_Requirements/
    ├── 07_Evaluation_Tasks/
    ├── 08_Evaluation_Tests/
    ├── 09_Standards_and_References/
    ├── 10_Parameter_Sets_and_Models/
    ├── 11_Tables_and_Figures/
    ├── 12_Evidence/
    └── 13_MOCs/
```

---

## 5. Ontology to implement

Implement a typed ontology. Every node must have a `type`.

### Mandatory node types

At minimum, support these node types:

- `methodology`
- `document`
- `functionality_class`
- `concept`
- `component`
- `subcomponent`
- `model`
- `parameter_set`
- `procedure`
- `property`
- `input`
- `requirement`
- `evaluation_task`
- `evaluation_test`
- `note`
- `table`
- `figure`
- `standard`
- `reference`
- `evidence_chunk`
- `annex`
- `term_alias`

If you need additional node types, add them conservatively and document them.

### Mandatory relation types

Support at least these edge types:

- `defines`
- `has_section`
- `has_glossary_term`
- `has_class`
- `has_component`
- `has_subcomponent`
- `has_model`
- `has_parameter_set`
- `has_property`
- `has_procedure`
- `has_input`
- `has_requirement`
- `has_task`
- `has_test`
- `has_note`
- `has_table`
- `has_figure`
- `includes`
- `uses`
- `depends_on`
- `requires`
- `requires_input`
- `supports`
- `aligned_with`
- `based_on`
- `composed_of`
- `feeds`
- `outputs`
- `transforms`
- `tracks`
- `constrains`
- `tailored_to`
- `validated_by`
- `tested_by`
- `described_in`
- `evidenced_by`
- `references`
- `same_as`
- `alias_of`
- `part_of`
- `related_to`

Document all relation types in `graph/relation_types.md`.

---

## 6. Extraction scope: what must be captured

You must capture the document at three levels.

### Level A. Normative structure

Extract the full structural skeleton of the document:

- document title,
- major sections,
- subsections,
- annexes,
- index of tables,
- index of figures.

Create notes and graph nodes for the five functionality classes:

- `CCN-PTRNG`
- `CCN-HPTRNG`
- `CCN-NPTRNG`
- `CCN-DRNG`
- `CCN-EDRNG`

Capture their definitions, objectives, inputs, evaluation tasks, and evaluation tests.

### Level B. Technical concept layer

Extract glossary concepts and structurally important technical entities, including but not limited to:

- analog noise source
- digitizer
- noise source
- raw random signal
- raw random numbers
- internal random numbers
- intermediate random numbers
- stochastic model
- analog stochastic model
- digital stochastic model
- digitization function
- health tests
- start-up test
- online test
- total failure test
- entropy pool
- entropy counter
- mixing function
- seed material
- seeding procedure
- reseeding procedure
- additional input
- fresh entropy
- internal state
- effective internal state
- forward secrecy
- backward secrecy
- enhanced backward secrecy
- enhanced forward secrecy
- statistical inconspicuousness
- DRNG formal model
- operational conditions
- operational environment
- environmental conditions
- security strength
- parameter sets such as `A_good`, `A_bad`, `A_real`

Do not stop at this list. Continue until all glossary and structurally important entities have been extracted.

### Level C. Evaluation workflow layer

Extract:

- all evaluation inputs for each class,
- all requirements identifiers like `[PTRNG.01]`,
- all evaluation task identifiers like `CCN-PTRNG-DESIGN`,
- all evaluation test identifiers like `CCN-PTRNG-DESIGN/BlockDesign`,
- all explicit note identifiers like `Note 47 [Integration Evidence]`,
- all explicit mapping relations among these items.

This layer is critical.

---

## 7. Graph-building rules

### Rule 1. Treat MEGA as a normative graph

The graph is not merely conceptual. It is also procedural.
This means:

- classes link to inputs,
- inputs link to requirements,
- classes link to tasks,
- tasks link to tests,
- notes constrain requirements and tests,
- components link to properties and procedures,
- standards link to the sections that invoke them.

### Rule 2. Preserve type distinctions

Do not collapse different kinds of things into generic notes.
For example:

- a `requirement` is not a `concept`,
- an `evaluation_task` is not an `evaluation_test`,
- an `input` is not an `evidence_chunk`,
- a `component` is not a `property`.

### Rule 3. Preserve stage distinctions

Do not merge:

- raw random signal
- raw random numbers
- internal random numbers
- intermediate random numbers

These must remain distinct nodes.

### Rule 4. Preserve class-specific meaning

The same term may have different meaning depending on class context.
For example:

- `internal random numbers` differs across PTRNG, HPTRNG, NPTRNG, DRNG, and EDRNG.
  Represent this correctly with contextual notes and edges.

### Rule 5. Evidence-first edges

Only add edges that are:

- explicitly stated,
- strongly implied by the document structure,
- or necessary for a faithful representation of section hierarchy.

If you infer an edge, mark it:

- `inference_level: low`
- `explicit: false`

Otherwise:

- `explicit: true`

### Rule 6. Keep alias handling explicit

When different names refer to the same entity, do not silently merge them.
Use:

- `alias_of`
- `same_as`
  only when the document supports equivalence.

---

## 8. Required per-note Markdown format

Every Markdown note in the vault must use YAML frontmatter.

Use this template and adapt as needed:

```md
---
id: mega-...
title: ...
type: ...
source_document: MEGA
source_file: mega.pdf
page_start: ...
page_end: ...
section_refs:
  - ...
requirement_ids:
  - ...
task_ids:
  - ...
test_ids:
  - ...
note_ids:
  - ...
aliases:
  - ...
tags:
  - mega
  - ...
status: grounded
needs_review: false
explicit_relations_verified: true
---

# Title

## Definition
...

## Role in MEGA
...

## Relations
- Parent: [[...]]
- Children: [[...]]
- Related concepts: [[...]]
- Required by: [[...]]
- Inputs: [[...]]
- Tasks: [[...]]
- Tests: [[...]]
- Standards: [[...]]
- Evidence: [[...]]

## Evidence
- Page X: "..."
- Page Y: "..."

## Notes
...

## Outgoing edges
- `relation_type` -> [[Target]]

## Incoming edges
- [[Source]] -> `relation_type`
```

### Important formatting requirements

- Use Obsidian wikilinks everywhere possible.
- Use one entity per file.
- Use stable file names.
- Prefer English note titles when the document is in English, but preserve official identifiers exactly.
- Preserve exact official IDs in titles where relevant.

---

## 9. File naming conventions

Use predictable filenames.

### Examples

- `vault/02_Functionality_Classes/CCN-PTRNG.md`
- `vault/05_Inputs/I_TDS.md`
- `vault/07_Evaluation_Tasks/CCN-PTRNG-DESIGN.md`
- `vault/08_Evaluation_Tests/CCN-PTRNG-DESIGN_BlockDesign.md`
- `vault/06_Requirements/PTRNG.01.md`
- `vault/03_Concepts/Analog_Noise_Source.md`
- `vault/10_Parameter_Sets_and_Models/A_good.md`
- `vault/09_Standards_and_References/SP_800-90B.md`

Replace slashes in file names with underscores when needed, but preserve the original identifier in frontmatter and title.

---

## 10. Mandatory core notes to create

At minimum, create these notes:

### Methodology and navigation

- `Home.md`
- `Methodology_Map.md`
- `Graph_Schema.md`
- `Open_Questions.md`
- `Navigation_MOC.md`
- `MEGA.md`

### Functionality classes

- one note for each of the five classes

### Standards and references

Create notes for at least:

- `CCN-MEMeC`
- `AIS-20`
- `AIS-31`
- `SP 800-90A`
- `SP 800-90B`
- `SP 800-90C`
- `FCRNG`
- `JEPROC` if it appears in the document

### Inputs

Create notes for every explicit input identifier, for example:

- `I_TDS`
- `I_IMP`
- `I_SM`
- `I_VAL`
- `I_IRN`
- `I_HEALTH`
- `I_TEST`
- `I_HPTRNG`
- `I_TDS_NP`
- `I_IMP_NP`
- `I_ENT_NP`
- `I_HEALTH_NP`
- `I_TEST_NP`
- `I_VQ_DRNG`
- `I_90A`
- `I_IMP_DRNG`

### Evaluation tasks and tests

Create notes for all explicit task and test identifiers in the document.

### Requirements

Create notes for all requirement identifiers across all classes.

### Notes

Create notes or embedded structured entries for all note identifiers that materially constrain interpretation, especially those that define:

- component boundaries,
- model definitions,
- health test logic,
- entropy conditions,
- compression conditions,
- startup conditions,
- interface requirements,
- traceability requirements.

---

## 11. Mandatory relation patterns

You must instantiate these relation patterns wherever the document supports them.

### Methodology-level

- `MEGA -> has_class -> CCN-PTRNG`
- `MEGA -> has_class -> CCN-HPTRNG`
- `MEGA -> has_class -> CCN-NPTRNG`
- `MEGA -> has_class -> CCN-DRNG`
- `MEGA -> has_class -> CCN-EDRNG`
- `MEGA -> supports -> CCN-MEMeC`
- `MEGA -> aligned_with -> AIS-20`
- `MEGA -> aligned_with -> AIS-31`
- `MEGA -> aligned_with -> SP 800-90A`
- `MEGA -> aligned_with -> SP 800-90B`
- `MEGA -> aligned_with -> SP 800-90C`

### PTRNG-level

- `CCN-PTRNG -> has_component -> Analog Noise Source`
- `CCN-PTRNG -> has_component -> Digitizer`
- `CCN-PTRNG -> has_component -> Post-Processing Component`
- `CCN-PTRNG -> has_component -> Health Tests`
- `Noise Source -> composed_of -> Analog Noise Source`
- `Noise Source -> composed_of -> Digitizer`
- `CCN-PTRNG -> has_model -> Analog Stochastic Model`
- `CCN-PTRNG -> has_model -> Digital Stochastic Model`
- `Health Tests -> includes -> Start-Up Test`
- `Health Tests -> includes -> Online Test`
- `Health Tests -> includes -> Total Failure Test`
- `Online Test -> tailored_to -> Stochastic Model`
- `Total Failure Test -> depends_on -> Failure Mode Analysis`

### HPTRNG-level

- `CCN-HPTRNG -> composed_of -> CCN-PTRNG`
- `CCN-HPTRNG -> composed_of -> CCN-DRNG`
- `CCN-HPTRNG -> uses -> Intermediate Random Numbers`
- `Compression Rate -> constrains -> CCN-HPTRNG`

### NPTRNG-level

- `CCN-NPTRNG -> has_component -> Entropy Pool`
- `CCN-NPTRNG -> has_component -> Entropy Counter`
- `CCN-NPTRNG -> has_component -> Mixing Function`
- `CCN-NPTRNG -> uses -> Non-Physical Noise Source`
- `Entropy Counter -> tracks -> Entropy Pool`
- `Mixing Function -> updates -> Entropy Pool`
- `Entropy Pool -> may_coincide_with -> Internal State`
- `CCN-NPTRNG -> uses_postprocessing -> CCN-DRNG`

### DRNG and EDRNG-level

- `CCN-DRNG -> has_procedure -> Seeding Procedure`
- `CCN-DRNG -> has_procedure -> Reseeding Procedure`
- `CCN-DRNG -> has_function -> State Transition Function`
- `CCN-DRNG -> has_function -> Output Function`
- `CCN-DRNG -> has_property -> Forward Secrecy`
- `CCN-DRNG -> has_property -> Backward Secrecy`
- `CCN-DRNG -> has_property -> Statistical Inconspicuousness`
- `CCN-DRNG -> has_model -> DRNG Formal Model`
- `CCN-EDRNG -> related_to -> Enhanced Forward Secrecy`
- `CCN-EDRNG -> related_to -> Enhanced Backward Secrecy`
- `High-Entropy Additional Input -> related_to -> CCN-EDRNG`

### Evaluation workflow

For every functionality class:

- `Class -> has_input -> Input`
- `Class -> has_requirement -> Requirement`
- `Class -> has_task -> Evaluation Task`
- `Evaluation Task -> has_test -> Evaluation Test`
- `Requirement -> constrained_by -> Note`
- `Evaluation Test -> requires_input -> Input`

Where the document supports it:

- `Evaluation Test -> validates -> Requirement`
- `Table -> summarizes -> Evaluation Task`
- `Annex A -> traces -> Evaluation Task`

### Evidence layer

Every non-trivial note must connect to:

- one or more `evidence_chunk` nodes via `evidenced_by`

---

## 12. Evidence extraction requirements

You must create an explicit evidence layer.

### Evidence chunk policy

Create evidence chunk files and nodes based on:

- coherent paragraph groups,
- table fragments,
- figure descriptions,
- note blocks,
- definition blocks.

Each evidence chunk must contain:

- source file,
- page number or page range,
- local text,
- extraction confidence,
- list of referenced entities.

### Evidence note format

Store evidence notes in:

- `vault/12_Evidence/`

Use names like:

- `EV_p008_intro_001.md`
- `EV_p026_ptrng_definition_001.md`

### Evidence backlinks

All concept and structural notes must link back to their evidence notes.

---

## 13. Table and figure handling

Create nodes and notes for all important tables and figures.

At minimum:

- all tables listing evaluation tests,
- all tables defining notes for requirements,
- all design scheme figures.

For each figure or table:

- create a note,
- describe what it contains,
- link it to relevant classes, components, tasks, and tests,
- link it to the section where it appears.

---

## 14. Requirement extraction policy

This is a full extraction task.

Create one note per requirement identifier.

For each requirement note:

- preserve the exact identifier,
- record the owning functionality class,
- store the normative text,
- link all associated notes,
- link all tasks and tests that evaluate it,
- link the inputs used to support it.

Use this structure:

```md
---
id: req-ptrng-01
title: PTRNG.01
type: requirement
owner_class: CCN-PTRNG
source_document: MEGA
...
---

# PTRNG.01

## Normative text
...

## Applies to
[[CCN-PTRNG]]

## Supported by notes
- [[Note_1_Functional_Design_Description]]
- [[Note_2_Analog_Noise_Source]]
...

## Evaluated by
- [[CCN-PTRNG-DESIGN]]
- [[CCN-PTRNG-DESIGN_BlockDesign]]

## Required inputs
- [[I_TDS]]

## Evidence
- [[EV_...]]
```

Repeat this for all requirement IDs across the full document.

---

## 15. Task and test extraction policy

Create one note per evaluation task and one per evaluation test.

### Evaluation task note must include

- exact task identifier,
- owning class,
- short official task description,
- linked tests,
- linked inputs,
- linked requirements,
- linked evidence.

### Evaluation test note must include

- exact test identifier,
- parent task,
- required inputs,
- procedural description,
- linked requirement(s),
- linked notes,
- linked evidence.

---

## 16. MOCs and navigation notes

Create MOC notes to make the vault usable by a human.

At minimum:

- `Methodology_MOC.md`
- `Functionality_Classes_MOC.md`
- `Glossary_MOC.md`
- `Inputs_MOC.md`
- `Requirements_MOC.md`
- `Evaluation_Tasks_MOC.md`
- `Evaluation_Tests_MOC.md`
- `Standards_MOC.md`
- `PTRNG_MOC.md`
- `HPTRNG_MOC.md`
- `NPTRNG_MOC.md`
- `DRNG_MOC.md`
- `EDRNG_MOC.md`

These notes should act as hubs with grouped wikilinks.

---

## 17. Graph visualization notes

Create Markdown notes containing Mermaid diagrams for Obsidian rendering.

At minimum create:

- one global methodology graph,
- one graph per functionality class,
- one graph for evaluation workflow,
- one graph for RNG stage flow,
- one graph for standards alignment.

Example style:

````md
```mermaid
graph TD
    MEGA --> CCN_PTRNG
    MEGA --> CCN_HPTRNG
    CCN_HPTRNG --> CCN_DRNG
    CCN_HPTRNG --> CCN_PTRNG
```
````

Use valid Mermaid syntax.

---

## 18. Validation and QA checks

Implement `scripts/validate_graph.py` and run it.

Validation must check:
1. every node has a type,
2. every edge has a valid relation type,
3. every note file has frontmatter,
4. every note except top-level home pages has at least one evidence link,
5. every requirement links to at least one class,
6. every evaluation test links to at least one parent task,
7. every task links to at least one class,
8. every input referenced by a test exists as a node,
9. duplicate nodes with trivial spelling differences are flagged,
10. dangling wikilinks are flagged,
11. ambiguous aliases are reported,
12. missing evidence coverage is reported.

Write all QA findings to:
- `data/intermediate/validation_report.md`

---

## 19. Implementation guidance

You may use Python and suitable local libraries for:
- PDF text extraction,
- parsing structured sections,
- generating Markdown,
- writing JSON and CSV exports.

Do not depend on online services.

Favor deterministic, readable scripts over clever but fragile code.

### Recommended pipeline
1. Extract PDF text by page.
2. Segment into sections and subsection blocks.
3. Extract explicit identifiers:
   - classes
   - requirements
   - tasks
   - tests
   - notes
   - inputs
   - standards
   - tables
   - figures
4. Extract glossary terms.
5. Build intermediate structured JSON.
6. Build graph nodes and edges.
7. Generate Markdown notes.
8. Generate MOCs and Mermaid visualizations.
9. Run validation.
10. Write a build summary.

---

## 20. What "complete" means in this task

For this task, "complete" means:

- all five functionality classes are represented,
- all explicit inputs are represented,
- all explicit requirement identifiers are represented,
- all explicit evaluation tasks are represented,
- all explicit evaluation tests are represented,
- all structurally important glossary terms are represented,
- all major component and model relations are represented,
- all important standards references are represented,
- all notes that materially constrain interpretation are represented,
- all generated notes are evidence-grounded,
- the Obsidian vault is navigable and coherent,
- the graph can be exported and validated.

If the document is partially difficult to parse, do not stop early.
Create a best-effort complete extraction and list unresolved issues in:
- `vault/00_Home/Open_Questions.md`
- `ASSUMPTIONS_AND_LIMITATIONS.md`

---

## 21. Non-negotiable constraints

- Do not hallucinate missing text.
- Do not silently merge concepts.
- Do not flatten the methodology into plain summaries.
- Do not omit requirements, tasks, or tests just because they are repetitive.
- Do not drop class-specific distinctions.
- Do not use generic filenames like `note1.md`.
- Do not produce only JSON without the Obsidian vault.
- Do not produce only Markdown without the graph exports.
- Do not leave the build non-reproducible.

---

## 22. Final output expected from you

By the end of the task, I expect:

1. a populated `MEGA_Knowledge_Graph/` directory,
2. a fully linked Obsidian vault under `vault/`,
3. graph exports under `graph/`,
4. working scripts under `scripts/`,
5. a `README.md` explaining how to open and use the vault,
6. a validation report,
7. a short final summary listing:
   - number of nodes,
   - number of edges,
   - number of requirement notes,
   - number of task notes,
   - number of test notes,
   - unresolved ambiguities.

Start now.
