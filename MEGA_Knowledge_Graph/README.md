# MEGA Knowledge Graph

This repository contains a fully linked Obsidian vault and typed knowledge graph extracted from `mega.pdf`, `NIST.SP.800-90B.pdf`, and `NIST.SP.800-90Ar1.pdf`.

## Outputs
- Graph nodes / edges: `1628` / `6653`
- Requirements: `61`
- Evaluation tasks: `19`
- Evaluation tests: `59`
- Notes: `88`
- SP 800-90B nodes / edges: `308` / `1110`
- SP 800-90A nodes / edges: `270` / `893`
- Cross-document mappings: `33`

## Key Locations
- `vault/`: Obsidian-ready Markdown vault
- `graph/`: JSON and CSV graph exports plus ontology files
- `data/extracted_text/`: page-level PDF extraction
- `data/intermediate/`: parsed entities, build summary, integration report, validation report, vault index
- `scripts/`: reproducible build scripts

## Use In Obsidian
Open the `vault/` directory as an Obsidian vault. Start from `vault/00_Home/Home.md`.

## Source Of Truth
Only `mega.pdf`, `NIST.SP.800-90B.pdf`, and `NIST.SP.800-90Ar1.pdf` are used as authoritative sources. Cross-document mappings are preserved explicitly rather than merged by default, and ambiguities remain in `vault/00_Home/Open_Questions.md`, `ASSUMPTIONS_AND_LIMITATIONS.md`, `data/intermediate/sp80090b_integration_report.md`, and `data/intermediate/sp80090a_integration_report.md`.
