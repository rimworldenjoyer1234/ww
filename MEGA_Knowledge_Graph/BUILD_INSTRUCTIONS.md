# Build Instructions

Run the pipeline from the `MEGA_Knowledge_Graph/` directory:

```bash
python3 scripts/extract_pdf.py
python3 scripts/build_graph.py
python3 scripts/build_obsidian_vault.py
python3 scripts/validate_graph.py
```

Artifacts are written in place under `data/`, `graph/`, and `vault/`.
