# Connectivity Report

## Summary

- Scope: full scan of `graph/*.json`, `graph/*.csv`, and the generated Obsidian vault under `vault/`
- Source of truth: `mega.pdf`
- Ontology preserved: yes
- Filenames preserved for surviving entities: yes
- Validation after repair: `0` errors, `0` warnings

## Before Repair

- Graph nodes: `1168`
- Graph edges: `2049`
- Weakly connected components: `55`
- Isolated nodes: `0`
- Weakly connected nodes with degree `<= 2`: `754`

### Isolated Nodes Before

- None. Every node had at least one evidence-driven edge, so there were no degree-0 nodes.

### Weakly Connected Nodes Before

Grouped by type:

- `component`: `1`
- `concept`: `97`
- `evidence_chunk`: `584`
- `figure`: `5`
- `model`: `2`
- `parameter_set`: `3`
- `property`: `1`
- `table`: `55`
- `term_alias`: `6`

Representative weak nodes before repair:

- `Effective Internal State` (`component`)
- `Additional Input` (`concept`)
- `Analog Stochastic Model` (`model`)
- `Security Strength` (`property`)
- `A_good`, `A_bad`, `A_real` (`parameter_set`)
- `Figure 1. CCN-PTRNG Design Scheme` through `Figure 5. CCN-EDRNG Design Scheme` (`figure`)
- `Table 2. Functional Design Review – Notes` and most note tables (`table`)
- Most `evidence_chunk` nodes, which only had `entity -> evidenced_by -> evidence_chunk`

## Repairs Applied

- Tightened glossary extraction so glossary terms are only created from real title lines, not sentence fragments or table-of-contents spillover.
- Re-grounded seeded entities away from pages `1` to `7` when a later in-document occurrence exists, which removed TOC-based evidence pollution.
- Normalized parameter-set extraction from mathematical-glyph glossary entries into the canonical parameter-set nodes `A_good`, `A_bad`, and `A_real`.
- Removed duplicate note-title aliases where the same plain alias referred to multiple note nodes.
- Removed the redundant alias node for `CCN-EDRNG-ALGORITHMIC/SecurityStrength`; the test node now carries the alias directly.
- Added section-ownership edges for:
  - requirements
  - evaluation tasks
  - evaluation tests
  - notes
  - tables
  - figures
- Added missing structural links required by the methodology:
  - `task -> has_requirement -> requirement`
  - `requirement -> part_of -> task`
  - `requirement -> requires_input -> input` when implied by the linked evaluation test inputs
  - `table -> summarizes -> requirement/test/class` when implied by the section or table title
  - `figure -> summarizes -> class`
- Added glossary structure links:
  - `1.4 GLOSSARY -> has_glossary_term -> term`
  - `term -> part_of -> 1.4 GLOSSARY`
- Added evidence-layer backlinks:
  - `evidence_chunk -> references -> entity`
  - `document -> includes -> evidence_chunk`
  - `section -> includes -> evidence_chunk` when section ownership exists
- Added conservative manual structural relations already supported by MEGA, including:
  - parameter-set ownership and model links for PTRNGs
  - RNG-stage flow links among `Analog Noise Source`, `Digitizer`, `Raw Random Signal`, `Raw Random Numbers`, and `Internal Random Numbers`
  - `Effective Internal State -> part_of -> Internal State`
  - `Security Strength` as a DRNG/EDRNG property
- Regenerated all Markdown notes so the repaired links appear in note bodies, not only in JSON/CSV exports.
- Regenerated MOCs and Mermaid diagrams from the repaired graph.

## After Repair

- Graph nodes: `1050`
- Graph edges: `4657`
- Weakly connected components: `1`
- Isolated nodes: `0`
- Weakly connected nodes with degree `<= 2`: `0`

### Isolated Nodes After

- None.

### Weakly Connected Nodes After

- None.

## Exact Output Updates

- Updated graph exports:
  - `graph/nodes.json`
  - `graph/edges.json`
  - `graph/nodes.csv`
  - `graph/edges.csv`
- Updated vault Markdown notes under `vault/`
- Updated MOCs and Mermaid-bearing navigation notes
- Updated validation output:
  - `data/intermediate/validation_report.md`

## Nodes Intentionally Left Isolated

- None.

## Ambiguities Preserved Instead Of Forced

- `I_ENT` remains an explicit uncertain input node rather than being silently merged into `I_ENT_NP`.
- The EDRNG `DRG.3.9` identifier discrepancy remains documented as an open question instead of being normalized into a fact not directly supported by the PDF.
