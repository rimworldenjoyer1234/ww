#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from build_graph import ALL_NODE_TYPES, ALL_RELATION_TYPES


HOME_FILES = {
    "Home",
    "Methodology_Map",
    "Graph_Schema",
    "Open_Questions",
    "Navigation_MOC",
}


SP90A_CORE_TITLES = {
    "SP 800-90A",
    "DRBG",
    "DRBG Mechanism",
    "Entropy Input",
    "Randomness Source",
    "Nonce",
    "Personalization String",
    "Additional Input",
    "Seed",
    "Seed Period",
    "Seedlife",
    "Internal State",
    "Working State",
    "Prediction Resistance",
    "Backtracking Resistance",
    "DRBG Mechanism Boundary",
    "Secure Channel",
    "Hash_DRBG",
    "HMAC_DRBG",
    "CTR_DRBG",
    "Hash_df",
    "Block_Cipher_df",
    "BCC",
    "Block_Encrypt",
    "Implementation Validation Testing",
    "Known Answer Testing",
    "Error Handling",
}


def parse_frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        match = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", line)
        if match:
            meta[match.group(1)] = match.group(2).strip()
    return meta


def normalize_title(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    graph_dir = root / "graph"
    vault_dir = root / "vault"
    intermediate_dir = root / "data" / "intermediate"
    report_path = intermediate_dir / "validation_report.md"
    crosswalk_report_path = intermediate_dir / "sp80090a_crosswalk_report.md"

    nodes = json.loads((graph_dir / "nodes.json").read_text(encoding="utf-8"))
    edges = json.loads((graph_dir / "edges.json").read_text(encoding="utf-8"))
    node_by_id = {node["id"]: node for node in nodes}

    errors: list[str] = []
    warnings: list[str] = []

    outgoing = defaultdict(list)
    incoming = defaultdict(list)
    for edge in edges:
        outgoing[edge["source"]].append(edge)
        incoming[edge["target"]].append(edge)

    for node in nodes:
        node_type = node.get("type")
        if not node_type:
            errors.append(f"Node `{node['id']}` is missing a `type`.")
        elif node_type not in ALL_NODE_TYPES:
            errors.append(f"Node `{node['id']}` has invalid type `{node_type}`.")

    for edge in edges:
        if edge.get("type") not in ALL_RELATION_TYPES:
            errors.append(f"Edge `{edge['id']}` has invalid relation type `{edge.get('type')}`.")
        if edge.get("source") not in node_by_id or edge.get("target") not in node_by_id:
            errors.append(f"Edge `{edge['id']}` references a missing source or target node.")

    input_titles = {node["title"] for node in nodes if node["type"] == "input"}
    for node in nodes:
        if node["type"] == "requirement":
            if not any(edge["type"] == "has_requirement" and node_by_id[edge["source"]]["type"] == "functionality_class" for edge in incoming[node["id"]]):
                errors.append(f"Requirement `{node['title']}` is not linked from any functionality class.")
        if node["type"] == "evaluation_test":
            if not any(edge["type"] == "has_test" for edge in incoming[node["id"]]):
                errors.append(f"Evaluation test `{node['title']}` is not linked from any evaluation task.")
            referenced_inputs = sorted(set(re.findall(r"\bI_[A-Z0-9_]+\b", node.get("content", ""))))
            for input_id in referenced_inputs:
                if input_id not in input_titles:
                    errors.append(f"Evaluation test `{node['title']}` references missing input `{input_id}`.")
        if node["type"] == "evaluation_task":
            if not any(edge["type"] == "has_task" for edge in incoming[node["id"]]):
                errors.append(f"Evaluation task `{node['title']}` is not linked from any functionality class.")
        if node["type"] == "mechanism" and node.get("source_document") == "SP 800-90A Rev. 1":
            if not any(edge["type"] in {"has_function", "has_state_component", "uses"} for edge in outgoing[node["id"]]):
                errors.append(f"SP 800-90A mechanism `{node['title']}` lacks function/state connectivity.")
        if node["type"] != "evidence_chunk":
            if not any(edge["type"] == "evidenced_by" for edge in outgoing[node["id"]]):
                errors.append(f"Node `{node['title']}` has no `evidenced_by` edge.")

    title_groups = defaultdict(list)
    alias_groups = defaultdict(set)
    for node in nodes:
        title_groups[(normalize_title(node["title"]), node.get("source_document", ""))].append(node)
        for alias in node.get("aliases", []):
            alias_groups[(alias.lower(), node.get("source_document", ""))].add(node["id"])
    for (normalized, source_document), group in title_groups.items():
        titles = sorted({node["title"] for node in group})
        if len(titles) > 1:
            warnings.append(f"Potential duplicate titles for normalized key `{normalized}` in source `{source_document}`: {', '.join(titles)}")
    for (alias, source_document), node_ids in sorted(alias_groups.items()):
        if len(node_ids) > 1:
            warnings.append(f"Alias `{alias}` resolves to multiple nodes in source `{source_document}`: {', '.join(sorted(node_ids))}")

    for title in sorted(SP90A_CORE_TITLES):
        matches = [node for node in nodes if node["title"] == title and node.get("source_document") == "SP 800-90A Rev. 1"]
        if not matches:
            errors.append(f"Missing SP 800-90A core node `{title}`.")
            continue
        if not any(any(edge["type"] == "evidenced_by" for edge in outgoing[node["id"]]) for node in matches):
            errors.append(f"SP 800-90A core node `{title}` has no evidence edge.")

    health_90a = [node["id"] for node in nodes if node["title"] == "Health Testing" and node.get("source_document") == "SP 800-90A Rev. 1"]
    health_90b = [node["id"] for node in nodes if node["title"] == "Health Tests" and node.get("source_document") == "SP 800-90B"]
    if health_90a and health_90b:
        if not any(
            edge["type"] == "is_distinct_from"
            and ((edge["source"] in health_90a and edge["target"] in health_90b) or (edge["source"] in health_90b and edge["target"] in health_90a))
            for edge in edges
        ):
            errors.append("SP 800-90A Health Testing is not explicitly marked distinct from SP 800-90B Health Tests.")
        if any(
            edge["type"] == "same_as"
            and ((edge["source"] in health_90a and edge["target"] in health_90b) or (edge["source"] in health_90b and edge["target"] in health_90a))
            for edge in edges
        ):
            errors.append("SP 800-90A Health Testing was silently merged with SP 800-90B Health Tests via `same_as`.")

    markdown_files = sorted(vault_dir.rglob("*.md"))
    valid_targets = set()
    for path in markdown_files:
        rel_no_ext = str(path.relative_to(vault_dir).with_suffix("")).replace("\\", "/")
        valid_targets.add(rel_no_ext)
        valid_targets.add(path.stem)

    crosswalk_files_checked = 0
    crosswalk_failures = 0

    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)
        if meta is None:
            errors.append(f"Markdown file `{path.relative_to(root)}` is missing YAML frontmatter.")
            continue

        rel_path = path.relative_to(root)
        is_home = path.parent.name == "00_Home" and path.stem in HOME_FILES
        is_evidence = path.parent.name == "12_Evidence"

        if not is_home and not is_evidence and "[[EV_" not in text:
            errors.append(f"Markdown file `{rel_path}` has no evidence wikilink.")

        for raw_target in re.findall(r"\[\[([^\]]+)\]\]", text):
            target = raw_target.split("|", 1)[0].split("#", 1)[0].strip()
            if target and target not in valid_targets:
                errors.append(f"Markdown file `{rel_path}` contains dangling wikilink `[[{raw_target}]]`.")

        mermaid_blocks = re.findall(r"```mermaid\n(.*?)```", text, flags=re.S)
        for block in mermaid_blocks:
            lines = [line.strip() for line in block.splitlines() if line.strip()]
            if not lines or not lines[0].startswith(("graph ", "flowchart ")):
                errors.append(f"Markdown file `{rel_path}` contains an invalid Mermaid block.")

        is_crosswalk = path.parent.name == "11_Crosswalks" or meta.get("type") == "crosswalk_note"
        if is_crosswalk:
            crosswalk_files_checked += 1
            mappings_ok = bool(re.search(r"## Documented Mappings\n(?:- .+\n)+", text))
            distinctions_ok = bool(re.search(r"## Documented Distinctions\n(?:- .+\n)+", text))
            if not mappings_ok or not distinctions_ok:
                crosswalk_failures += 1
                errors.append(f"Crosswalk note `{rel_path}` is missing a documented mapping or distinction section.")

    sp90a_sp90b_edges = [
        edge
        for edge in edges
        if {node_by_id[edge["source"]]["source_document"], node_by_id[edge["target"]]["source_document"]}
        == {"SP 800-90A Rev. 1", "SP 800-90B"}
        and edge["type"] in {"maps_to", "related_to", "partially_equivalent_to", "depends_on", "references", "is_distinct_from"}
    ]
    mega_sp90a_edges = [
        edge
        for edge in edges
        if {node_by_id[edge["source"]]["source_document"], node_by_id[edge["target"]]["source_document"]}
        == {"MEGA", "SP 800-90A Rev. 1"}
        and edge["type"] in {"maps_to", "related_to", "partially_equivalent_to", "depends_on", "references", "inspired_by"}
    ]

    report_lines = [
        "# Validation Report",
        "",
        f"- Total nodes: `{len(nodes)}`",
        f"- Total edges: `{len(edges)}`",
        f"- Markdown files checked: `{len(markdown_files)}`",
        f"- Crosswalk notes checked: `{crosswalk_files_checked}`",
        f"- Errors: `{len(errors)}`",
        f"- Warnings: `{len(warnings)}`",
        "",
        "## Errors",
        *([f"- {item}" for item in errors] or ["- None."]),
        "",
        "## Warnings",
        *([f"- {item}" for item in warnings] or ["- None."]),
    ]
    report_path.write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    crosswalk_report_lines = [
        "# SP 800-90A Crosswalk Report",
        "",
        f"- SP 800-90A ↔ SP 800-90B edges: `{len(sp90a_sp90b_edges)}`",
        f"- MEGA ↔ SP 800-90A edges: `{len(mega_sp90a_edges)}`",
        f"- Crosswalk note validation failures: `{crosswalk_failures}`",
        "",
        "## SP 800-90A ↔ SP 800-90B",
        *([f"- `{node_by_id[edge['source']]['title']}` -> `{edge['type']}` -> `{node_by_id[edge['target']]['title']}`" for edge in sp90a_sp90b_edges] or ["- None."]),
        "",
        "## MEGA ↔ SP 800-90A",
        *([f"- `{node_by_id[edge['source']]['title']}` -> `{edge['type']}` -> `{node_by_id[edge['target']]['title']}`" for edge in mega_sp90a_edges] or ["- None."]),
        "",
        "## Validation Issues",
        *([f"- {item}" for item in errors if "Crosswalk" in item or "Health Testing" in item or "SP 800-90A" in item] or ["- None."]),
    ]
    crosswalk_report_path.write_text("\n".join(crosswalk_report_lines) + "\n", encoding="utf-8")

    print(json.dumps({"errors": len(errors), "warnings": len(warnings)}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
