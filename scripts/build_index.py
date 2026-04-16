from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import List, Dict, Any

import numpy as np
import requests

OLLAMA_URL = "http://localhost:11434/api/embeddings"
EMBED_MODEL = "nomic-embed-text"

EVIDENCE_DIRS = [
    Path("vault/12_Evidence"),
]

OUT_DIR = Path("data/index")
OUT_DIR.mkdir(parents=True, exist_ok=True)

def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")

def clean_text(text: str) -> str:
    text = re.sub(r"---.*?---", "", text, flags=re.DOTALL)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def embed(text: str) -> List[float]:
    resp = requests.post(
        OLLAMA_URL,
        json={"model": EMBED_MODEL, "prompt": text},
        timeout=120,
    )
    resp.raise_for_status()
    data = resp.json()
    return data["embedding"]

def collect_docs() -> List[Dict[str, Any]]:
    docs = []
    for folder in EVIDENCE_DIRS:
        if not folder.exists():
            continue
        for path in folder.rglob("*.md"):
            text = clean_text(read_text(path))
            if len(text) < 40:
                continue
            docs.append({
                "id": path.stem,
                "path": str(path),
                "text": text,
            })
    return docs

def main() -> None:
    docs = collect_docs()
    if not docs:
        raise RuntimeError("No evidence documents found.")

    vectors = []
    for doc in docs:
        vec = embed(doc["text"])
        vectors.append(vec)

    matrix = np.array(vectors, dtype=np.float32)
    np.save(OUT_DIR / "embeddings.npy", matrix)

    with open(OUT_DIR / "documents.json", "w", encoding="utf-8") as f:
        json.dump(docs, f, ensure_ascii=False, indent=2)

    print(f"Indexed {len(docs)} documents.")

if __name__ == "__main__":
    main()
