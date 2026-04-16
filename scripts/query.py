from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import requests

OLLAMA_EMBED_URL = "http://localhost:11434/api/embeddings"
OLLAMA_GEN_URL = "http://localhost:11434/api/generate"

EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "qwen2.5:3b"

GRAPH_NODES = Path("graph/nodes.json")
GRAPH_EDGES = Path("graph/edges.json")
DOCS_JSON = Path("data/index/documents.json")
EMB_FILE = Path("data/index/embeddings.npy")


def load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize_text(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def embed(text: str) -> np.ndarray:
    resp = requests.post(
        OLLAMA_EMBED_URL,
        json={"model": EMBED_MODEL, "prompt": text},
        timeout=120,
    )
    resp.raise_for_status()
    data = resp.json()
    return np.array(data["embedding"], dtype=np.float32)


def cosine_search(query: str, docs: List[Dict[str, Any]], mat: np.ndarray, k: int = 5) -> List[Dict[str, Any]]:
    q = embed(query)
    q = q / (np.linalg.norm(q) + 1e-12)
    m = mat / (np.linalg.norm(mat, axis=1, keepdims=True) + 1e-12)
    sims = m @ q
    idx = np.argsort(-sims)[:k]

    results = []
    for i in idx:
        doc = dict(docs[i])
        doc["score"] = float(sims[i])
        results.append(doc)
    return results


def resolve_nodes(question: str, nodes: List[Dict[str, Any]], limit: int = 10) -> List[Dict[str, Any]]:
    q = normalize_text(question)
    q_tokens = set(q.split())

    scored = []
    for node in nodes:
        texts = [
            str(node.get("id", "")),
            str(node.get("label", "")),
            str(node.get("title", "")),
        ]
        aliases = node.get("aliases", []) or []
        texts.extend(str(a) for a in aliases)

        hay = " ".join(normalize_text(t) for t in texts if t)
        hay_tokens = set(hay.split())

        overlap = len(q_tokens & hay_tokens)
        if overlap > 0:
            scored.append((overlap, node))

    scored.sort(key=lambda x: -x[0])
    return [node for _, node in scored[:limit]]


def expand_edges(seed_nodes: List[Dict[str, Any]], edges: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    seed_ids = {n.get("id") for n in seed_nodes}
    selected = []
    seen = set()

    for edge in edges:
        src = edge.get("source")
        tgt = edge.get("target")
        key = (src, edge.get("relation"), tgt)
        if (src in seed_ids) or (tgt in seed_ids):
            if key not in seen:
                selected.append(edge)
                seen.add(key)

    return selected


def truncate(text: str, max_chars: int = 1400) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "..."


def build_prompt(
    question: str,
    nodes: List[Dict[str, Any]],
    edges: List[Dict[str, Any]],
    docs: List[Dict[str, Any]],
) -> str:
    nodes_txt = "\n".join(
        f"- id={n.get('id')} | type={n.get('type')} | label={n.get('label', n.get('title', ''))}"
        for n in nodes
    ) or "- none"

    edges_txt = "\n".join(
        f"- {e.get('source')} -> {e.get('relation')} -> {e.get('target')}"
        for e in edges[:60]
    ) or "- none"

    docs_txt = "\n\n".join(
        f"[{d['path']} | score={d['score']:.4f}]\n{truncate(d['text'])}"
        for d in docs
    ) or "[no evidence]"

    return f"""
You answer questions over a local grounded knowledge graph and evidence notes.

Rules:
- Use only the provided nodes, edges, and evidence.
- Do not invent equivalences.
- If two concepts are related but distinct, say so clearly.
- If evidence is insufficient, say so.
- Prefer concise, technical answers.
- Mention which document context is relevant when useful.

Question:
{question}

Relevant nodes:
{nodes_txt}

Relevant edges:
{edges_txt}

Evidence:
{docs_txt}

Write the answer in this structure:
1. Answer
2. Key distinctions
3. Evidence basis
""".strip()


def ask_llm(prompt: str) -> str:
    resp = requests.post(
        OLLAMA_GEN_URL,
        json={
            "model": CHAT_MODEL,
            "prompt": prompt,
            "stream": False,
        },
        timeout=300,
    )
    resp.raise_for_status()
    data = resp.json()
    return data["response"].strip()


def main() -> None:
    if len(sys.argv) < 2:
        print('Usage: python ../scripts/query.py "your question"')
        sys.exit(1)

    question = sys.argv[1]

    nodes = load_json(GRAPH_NODES)
    edges = load_json(GRAPH_EDGES)
    docs = load_json(DOCS_JSON)
    mat = np.load(EMB_FILE)

    candidate_nodes = resolve_nodes(question, nodes, limit=10)
    candidate_edges = expand_edges(candidate_nodes, edges)
    evidence_docs = cosine_search(question, docs, mat, k=5)

    prompt = build_prompt(question, candidate_nodes, candidate_edges, evidence_docs)
    answer = ask_llm(prompt)

    print("\n=== Relevant Nodes ===")
    for n in candidate_nodes:
        print(f"- {n.get('id')} | {n.get('type')} | {n.get('label', n.get('title', ''))}")

    print("\n=== Evidence ===")
    for d in evidence_docs:
        print(f"- {d['path']} (score={d['score']:.4f})")

    print("\n=== Answer ===\n")
    print(answer)


if __name__ == "__main__":
    main()
