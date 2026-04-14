#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import shutil
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


HOME_FILES = {
    "Home",
    "Methodology_Map",
    "Graph_Schema",
    "Open_Questions",
    "Navigation_MOC",
}

VAULT_FOLDERS = [
    "00_Home",
    "01_Methodology",
    "02_Functionality_Classes",
    "03_Concepts",
    "04_Components",
    "05_Inputs",
    "06_Requirements",
    "07_Evaluation_Tasks",
    "08_Evaluation_Tests",
    "09_Standards_and_References",
    "09_Standards_and_References/SP_800-90A",
    "10_Parameter_Sets_and_Models",
    "11_Tables_and_Figures",
    "11_Crosswalks",
    "12_Evidence",
    "13_MOCs",
]


def safe_slug(text: str, sep: str = "_") -> str:
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    normalized = normalized.replace("/", sep)
    normalized = re.sub(r"[^A-Za-z0-9._-]+", sep, normalized)
    normalized = re.sub(rf"{re.escape(sep)}+", sep, normalized).strip(sep)
    return normalized or "item"


def mermaid_id(text: str) -> str:
    return safe_slug(text, sep="_").upper()


def yaml_scalar(value) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    text = str(value)
    if text == "" or re.search(r"[:#\[\]\{\},&*!?|>'\"%@`]", text) or text.strip() != text:
        return json.dumps(text, ensure_ascii=False)
    return text


def yaml_lines(data: dict) -> list[str]:
    lines = ["---"]
    for key, value in data.items():
        if isinstance(value, list):
            if not value:
                lines.append(f"{key}: []")
                continue
            lines.append(f"{key}:")
            for item in value:
                lines.append(f"  - {yaml_scalar(item)}")
            continue
        lines.append(f"{key}: {yaml_scalar(value)}")
    lines.append("---")
    return lines


def note_folder(node: dict) -> str:
    node_type = node["type"]
    if node.get("source_document") == "SP 800-90A Rev. 1" and node_type != "evidence_chunk":
        return "09_Standards_and_References/SP_800-90A"
    if node_type == "methodology":
        return "01_Methodology"
    if node_type in {"document", "section", "annex"}:
        return "01_Methodology"
    if node_type == "functionality_class":
        return "02_Functionality_Classes"
    if node_type in {"concept", "property", "procedure", "function", "term_alias", "mechanism", "state_component", "boundary", "security_property"}:
        return "03_Concepts"
    if node_type in {"component", "subcomponent"}:
        return "04_Components"
    if node_type == "input":
        return "05_Inputs"
    if node_type in {"requirement", "note"}:
        return "06_Requirements"
    if node_type == "evaluation_task":
        return "07_Evaluation_Tasks"
    if node_type == "evaluation_test":
        return "08_Evaluation_Tests"
    if node_type in {"standard", "reference"}:
        return "09_Standards_and_References"
    if node_type in {"model", "parameter_set"}:
        return "10_Parameter_Sets_and_Models"
    if node_type in {"table", "figure"}:
        return "11_Tables_and_Figures"
    if node_type == "evidence_chunk":
        return "12_Evidence"
    if node_type == "crosswalk_note":
        return "11_Crosswalks"
    return "01_Methodology"


def note_basename(node: dict) -> str:
    title = node["title"]
    source_document = node.get("source_document", "MEGA")

    if node["type"] == "methodology" and title == "MEGA":
        basename = "MEGA"
    elif node["type"] == "document":
        if source_document == "MEGA":
            basename = "MEGA_Source_Document"
        elif source_document == "SP 800-90B":
            basename = "SP800-90B_Source_Document"
        elif source_document == "SP 800-90A Rev. 1":
            basename = "SP_800-90A"
        else:
            basename = safe_slug(title, sep="_")
    elif node["type"] == "input":
        basename = safe_slug(title, sep="_")
    elif node["type"] == "requirement":
        basename = safe_slug(title, sep="_")
    elif node["type"] == "evaluation_task":
        basename = safe_slug(title, sep="_")
    elif node["type"] == "evaluation_test":
        basename = safe_slug(title.replace("/", "_"), sep="_")
    elif node["type"] == "note":
        match = re.match(r"Note\s+(\d+)\s+\[(.+)\]", title)
        if match:
            basename = f"Note_{int(match.group(1)):02d}_{safe_slug(match.group(2), sep='_')}"
        else:
            basename = safe_slug(title, sep="_")
    elif node["type"] == "table":
        basename = safe_slug(title.replace(". ", "_"), sep="_")
    elif node["type"] == "figure":
        basename = safe_slug(title.replace(". ", "_"), sep="_")
    else:
        basename = safe_slug(title, sep="_")

    if source_document == "SP 800-90B" and node["type"] != "evidence_chunk":
        return f"SP800-90B_{basename}"
    return basename


def trim_text(text: str, limit: int = 900) -> str:
    normalized = re.sub(r"\s+", " ", (text or "")).strip()
    if len(normalized) <= limit:
        return normalized
    return normalized[: limit - 3].rstrip() + "..."


def relation_line(links: list[str]) -> str:
    unique_links = list(dict.fromkeys(links))
    return ", ".join(unique_links) if unique_links else "None recorded."


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    graph_dir = root / "graph"
    vault_dir = root / "vault"
    intermediate_dir = root / "data" / "intermediate"

    nodes = json.loads((graph_dir / "nodes.json").read_text(encoding="utf-8"))
    edges = json.loads((graph_dir / "edges.json").read_text(encoding="utf-8"))
    summary = json.loads((intermediate_dir / "build_summary.json").read_text(encoding="utf-8"))

    node_by_id = {node["id"]: node for node in nodes}
    outgoing = defaultdict(list)
    incoming = defaultdict(list)
    for edge in edges:
        outgoing[edge["source"]].append(edge)
        incoming[edge["target"]].append(edge)

    if vault_dir.exists():
        shutil.rmtree(vault_dir)
    for folder in VAULT_FOLDERS:
        (vault_dir / folder).mkdir(parents=True, exist_ok=True)

    note_index = {}
    basename_index = defaultdict(list)
    for node in nodes:
        folder = note_folder(node)
        basename = note_basename(node)
        rel_path = Path(folder) / f"{basename}.md"
        note_index[node["id"]] = {
            "folder": folder,
            "basename": basename,
            "relative_path": str(rel_path),
            "link_path": str(rel_path.with_suffix("")).replace("\\", "/"),
            "absolute_path": str(vault_dir / rel_path),
        }
        basename_index[basename].append(node["id"])

    def wiki(node_id: str) -> str:
        if node_id not in note_index:
            return node_id
        target = note_index[node_id]
        title = node_by_id[node_id]["title"]
        duplicate_basename = len(basename_index[target["basename"]]) > 1
        link_target = target["link_path"] if duplicate_basename else target["basename"]
        if target["basename"] == title and not duplicate_basename:
            return f"[[{link_target}]]"
        return f"[[{link_target}|{title}]]"

    def write_note(rel_path: str, content: str) -> None:
        path = vault_dir / rel_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content.rstrip() + "\n", encoding="utf-8")

    def render_node_note(node: dict) -> str:
        node_out = sorted(outgoing[node["id"]], key=lambda edge: (edge["type"], node_by_id[edge["target"]]["title"]))
        node_in = sorted(incoming[node["id"]], key=lambda edge: (edge["type"], node_by_id[edge["source"]]["title"]))
        children_links = [wiki(edge["target"]) for edge in node_out if edge["type"] in {"has_section", "has_component", "has_subcomponent", "has_model", "has_parameter_set", "has_property", "has_procedure", "has_function", "has_mechanism", "has_state_component", "has_boundary", "has_input", "has_requirement", "has_task", "has_test", "has_note", "has_table", "has_figure", "includes", "composed_of"}]
        parent_links = [wiki(edge["target"]) for edge in node_out if edge["type"] in {"part_of"}] + [wiki(edge["source"]) for edge in node_in if edge["type"] in {"has_section", "has_task", "has_requirement", "has_input", "has_table", "has_figure", "has_note", "has_glossary_term", "includes", "has_mechanism", "has_state_component", "has_boundary"}]
        related_links = [wiki(edge["target"]) for edge in node_out if edge["type"] in {"uses", "depends_on", "supports", "aligned_with", "based_on", "feeds", "outputs", "produces", "transforms", "tracks", "constrains", "tailored_to", "references", "same_as", "alias_of", "related_to", "updates", "may_coincide_with", "uses_postprocessing", "summarizes", "maps_to", "inspired_by", "partially_equivalent_to", "reseeds_with", "protects", "is_distinct_from", "may_depend_on", "may_use", "tests", "leads_to"}]
        required_by_links = [wiki(edge["source"]) for edge in node_in if edge["type"] in {"requires", "requires_input", "supports", "validated_by", "has_requirement", "has_input", "tests"}]
        input_links = [wiki(edge["target"]) for edge in node_out if edge["type"] in {"has_input", "requires_input", "reseeds_with"}] + [wiki(edge["source"]) for edge in node_in if edge["type"] in {"requires_input", "reseeds_with"}]
        task_links = [wiki(edge["target"]) for edge in node_out if edge["type"] == "has_task"] + [wiki(edge["source"]) for edge in node_in if edge["type"] == "has_task"]
        test_links = [wiki(edge["target"]) for edge in node_out if edge["type"] in {"has_test", "validated_by", "tested_by"}] + [wiki(edge["source"]) for edge in node_in if edge["type"] in {"has_test", "validates"}]
        standard_links = [wiki(edge["target"]) for edge in node_out if node_by_id[edge["target"]]["type"] in {"standard", "reference"}] + [wiki(edge["source"]) for edge in node_in if node_by_id[edge["source"]]["type"] in {"standard", "reference"}]
        evidence_links = [wiki(edge["target"]) for edge in node_out if edge["type"] == "evidenced_by"]

        section_refs = node.get("section_refs", [])
        content = node.get("content", "").strip()
        frontmatter = {
            "id": node["id"],
            "title": node["title"],
            "type": node["type"],
            "source_document": node.get("source_document", "MEGA"),
            "source_file": node.get("source_file", "mega.pdf"),
            "page_start": node.get("page_start"),
            "page_end": node.get("page_end"),
            "section_refs": section_refs,
            "requirement_ids": node.get("requirement_ids", []),
            "task_ids": node.get("task_ids", []),
            "test_ids": node.get("test_ids", []),
            "note_ids": node.get("note_ids", []),
            "aliases": node.get("aliases", []),
            "tags": node.get("tags", []),
            "status": node.get("status", "grounded"),
            "needs_review": node.get("needs_review", False),
            "explicit_relations_verified": node.get("explicit_relations_verified", True),
        }
        if node.get("owner_class"):
            frontmatter["owner_class"] = node["owner_class"]
        if node.get("extraction_confidence"):
            frontmatter["extraction_confidence"] = node["extraction_confidence"]
        if node.get("referenced_entities"):
            frontmatter["referenced_entities"] = [node_by_id[item]["title"] if item in node_by_id else item for item in node["referenced_entities"]]

        label = {
            "requirement": "Normative text",
            "evaluation_task": "Task description",
            "evaluation_test": "Procedural description",
            "note": "Normative note",
            "table": "Table contents",
            "figure": "Figure contents",
            "input": "Input description",
            "evidence_chunk": "Evidence text",
        }.get(node["type"], "Definition")

        role = f"This {node['type'].replace('_', ' ')} is grounded in {node.get('source_document', 'MEGA')}"
        if section_refs:
            role += f" and traced to {', '.join(section_refs)}."
        else:
            role += "."
        if node.get("owner_class"):
            role += f" It is associated with {node['owner_class']}."
        if node["type"] == "evidence_chunk" and node.get("referenced_entities"):
            linked_entities = [wiki(item) for item in node["referenced_entities"] if item in note_index]
            if linked_entities:
                role += f" It supports {', '.join(linked_entities)}."

        evidence_lines = []
        if evidence_links:
            excerpt = trim_text(content, 600) if content else node["title"]
            evidence_lines.append(f"- Pages {node.get('page_start')} to {node.get('page_end')}: {excerpt}")
            evidence_lines.append(f"- Evidence notes: {', '.join(evidence_links)}")
        elif node["type"] == "evidence_chunk":
            evidence_lines.append(f"- Supported entities: {', '.join(wiki(item) for item in node.get('referenced_entities', []) if item in note_index) or 'None recorded.'}")

        note_lines = yaml_lines(frontmatter)
        note_lines.extend(
            [
                "",
                f"# {node['title']}",
                "",
                f"## {label}",
                content or "No direct text block was extracted for this entity.",
                "",
                "## Role in Source Document",
                role,
                "",
                "## Relations",
                f"- Parent: {relation_line(parent_links)}",
                f"- Children: {relation_line(children_links)}",
                f"- Related concepts: {relation_line(sorted(set(related_links)))}",
                f"- Required by: {relation_line(sorted(set(required_by_links)))}",
                f"- Inputs: {relation_line(sorted(set(input_links)))}",
                f"- Tasks: {relation_line(sorted(set(task_links)))}",
                f"- Tests: {relation_line(sorted(set(test_links)))}",
                f"- Standards: {relation_line(sorted(set(standard_links)))}",
                f"- Evidence: {relation_line(evidence_links)}",
                "",
                "## Evidence",
            ]
        )
        note_lines.extend(evidence_lines or ["- Evidence note generation is pending review."])
        note_lines.extend(
            [
                "",
                "## Notes",
                f"- Status: `{node.get('status', 'grounded')}`",
                f"- Needs review: `{str(node.get('needs_review', False)).lower()}`",
                f"- Explicit relations verified: `{str(node.get('explicit_relations_verified', True)).lower()}`",
                "",
                "## Outgoing edges",
            ]
        )
        if node_out:
            note_lines.extend([f"- `{edge['type']}` -> {wiki(edge['target'])}" for edge in node_out])
        else:
            note_lines.append("- None recorded.")
        note_lines.extend(["", "## Incoming edges"])
        if node_in:
            note_lines.extend([f"- {wiki(edge['source'])} -> `{edge['type']}`" for edge in node_in])
        else:
            note_lines.append("- None recorded.")
        return "\n".join(note_lines)

    for node in nodes:
        write_note(note_index[node["id"]]["relative_path"], render_node_note(node))

    counts = Counter(node["type"] for node in nodes)
    methodology_id = next(node["id"] for node in nodes if node["type"] == "methodology" and node["title"] == "MEGA")
    sp_document_id = next((node["id"] for node in nodes if node["type"] == "document" and node.get("source_document") == "SP 800-90B"), None)
    sp90a_document_id = next((node["id"] for node in nodes if node["type"] == "document" and node.get("source_document") == "SP 800-90A Rev. 1"), None)
    class_ids = [node["id"] for node in nodes if node["type"] == "functionality_class"]
    class_titles = [node_by_id[node_id]["title"] for node_id in class_ids]
    standard_ids = [node["id"] for node in nodes if node["type"] == "standard"]
    sp_section_ids = [node["id"] for node in nodes if node["type"] in {"section", "annex"} and node.get("source_document") == "SP 800-90B"]
    sp_concept_ids = [node["id"] for node in nodes if node["type"] in {"concept", "component", "model", "procedure", "property", "function"} and node.get("source_document") == "SP 800-90B"]
    sp90a_section_ids = [node["id"] for node in nodes if node["type"] in {"section", "annex"} and node.get("source_document") == "SP 800-90A Rev. 1"]
    sp90a_concept_ids = [node["id"] for node in nodes if node["source_document"] == "SP 800-90A Rev. 1" and node["type"] in {"concept", "component", "procedure", "function", "mechanism", "state_component", "boundary", "security_property", "input"}]
    requirement_ids = [node["id"] for node in nodes if node["type"] == "requirement"]
    task_ids = [node["id"] for node in nodes if node["type"] == "evaluation_task"]
    test_ids = [node["id"] for node in nodes if node["type"] == "evaluation_test"]
    input_ids = [node["id"] for node in nodes if node["type"] == "input"]
    note_ids = [node["id"] for node in nodes if node["type"] == "note"]
    table_ids = [node["id"] for node in nodes if node["type"] == "table"]
    figure_ids = [node["id"] for node in nodes if node["type"] == "figure"]

    global_mermaid = [
        "```mermaid",
        "graph TD",
        f"    {mermaid_id('MEGA')}[\"MEGA\"]",
    ]
    for class_title in class_titles:
        global_mermaid.append(f"    {mermaid_id('MEGA')} --> {mermaid_id(class_title)}[\"{class_title}\"]")
    if sp_document_id:
        global_mermaid.append(f"    {mermaid_id('MEGA')} -. crosswalk .-> {mermaid_id('SP80090BDOC')}[\"SP 800-90B\"]")
        for title in ["Noise Source", "Raw Random Numbers", "Post-Processing Component"]:
            matches = [node for node in nodes if node["title"] == title]
            if len(matches) == 2:
                left, right = matches
                global_mermaid.append(f"    {mermaid_id(left['id'])}[\"{left['title']}\"] -.-> {mermaid_id(right['id'])}[\"{right['title']}\"]")
    if sp90a_document_id:
        global_mermaid.append(f"    {mermaid_id('MEGA')} -. crosswalk .-> {mermaid_id('SP80090ADOC')}[\"SP 800-90A\"]")
        global_mermaid.append(f"    {mermaid_id('SP80090ADOC')} -. related .-> {mermaid_id('SP80090BDOC')}[\"SP 800-90B\"]")
    global_mermaid.append("```")

    workflow_mermaid = [
        "```mermaid",
        "graph TD",
        "    CLASS[\"Functionality Class\"] --> INPUT[\"Input\"]",
        "    CLASS --> TASK[\"Evaluation Task\"]",
        "    TASK --> TEST[\"Evaluation Test\"]",
        "    TEST --> REQ[\"Requirement\"]",
        "    REQ --> EV[\"Evidence Chunk\"]",
        "```",
    ]

    stage_terms = [
        "Raw Random Signal",
        "Raw Random Numbers",
        "Intermediate Random Numbers",
        "Internal Random Numbers",
        "Seed Material",
    ]
    stage_nodes = [node_id for node_id, node in node_by_id.items() if node["title"] in stage_terms]
    stage_mermaid = ["```mermaid", "graph LR"]
    for node_id in stage_nodes:
        stage_mermaid.append(f"    {mermaid_id(node_by_id[node_id]['title'])}[\"{node_by_id[node_id]['title']}\"]")
    for left, right in zip(stage_terms, stage_terms[1:]):
        stage_mermaid.append(f"    {mermaid_id(left)} --> {mermaid_id(right)}")
    stage_mermaid.append("```")

    standards_mermaid = ["```mermaid", "graph TD", f"    {mermaid_id('MEGA')}[\"MEGA\"]"]
    for standard_id in standard_ids:
        standards_mermaid.append(f"    {mermaid_id('MEGA')} --> {mermaid_id(node_by_id[standard_id]['title'])}[\"{node_by_id[standard_id]['title']}\"]")
    if sp_document_id:
        standards_mermaid.append(f"    {mermaid_id(node_by_id[sp_document_id]['title'])}[\"SP 800-90B Source Document\"]")
        standards_mermaid.append(f"    {mermaid_id('MEGA')} --> {mermaid_id(node_by_id[sp_document_id]['title'])}")
    if sp90a_document_id:
        standards_mermaid.append(f"    {mermaid_id(node_by_id[sp90a_document_id]['title'])}[\"SP 800-90A\"]")
        standards_mermaid.append(f"    {mermaid_id('MEGA')} --> {mermaid_id(node_by_id[sp90a_document_id]['title'])}")
    standards_mermaid.append("```")

    home_lines = yaml_lines(
        {
            "id": "home",
            "title": "Home",
            "type": "dashboard",
            "source_document": "MEGA",
            "source_file": "mega.pdf",
            "page_start": 1,
            "page_end": 143,
            "section_refs": [],
            "requirement_ids": [],
            "task_ids": [],
            "test_ids": [],
            "note_ids": [],
            "aliases": [],
            "tags": ["mega", "dashboard"],
            "status": "grounded",
            "needs_review": False,
            "explicit_relations_verified": True,
        }
    )
    home_lines.extend(
        [
            "",
            "# Home",
            "",
            "## Overview",
            f"- Methodology: {wiki(methodology_id)}",
            *( [f"- SP 800-90B source: {wiki(sp_document_id)}"] if sp_document_id else [] ),
            *( [f"- SP 800-90A source: {wiki(sp90a_document_id)}"] if sp90a_document_id else [] ),
            f"- Functionality classes: {', '.join(wiki(node_id) for node_id in class_ids)}",
            f"- Requirements: `{summary['requirement_count']}`",
            f"- Evaluation tasks: `{summary['task_count']}`",
            f"- Evaluation tests: `{summary['test_count']}`",
            f"- Notes: `{summary['note_count']}`",
            f"- New SP 800-90B nodes / edges: `{summary.get('sp80090b_new_node_count', 0)}` / `{summary.get('sp80090b_new_edge_count', 0)}`",
            f"- New SP 800-90A nodes / edges: `{summary.get('sp80090a_new_node_count', 0)}` / `{summary.get('sp80090a_new_edge_count', 0)}`",
            f"- Cross-document mappings: `{summary.get('cross_document_mapping_count', 0)}`",
            f"- Total graph nodes / edges: `{summary['node_count']}` / `{summary['edge_count']}`",
            "",
            "## Navigation",
            "- [[Methodology_Map]]",
            "- [[Graph_Schema]]",
            "- [[Open_Questions]]",
            "- [[Navigation_MOC]]",
            "- [[Methodology_MOC]]",
            "- [[Functionality_Classes_MOC]]",
            "- [[SP800-90B_MOC]]",
            "- [[SP_800-90A_MOC]]",
            "- [[Glossary_MOC]]",
            "- [[Inputs_MOC]]",
            "- [[Requirements_MOC]]",
            "- [[Evaluation_Tasks_MOC]]",
            "- [[Evaluation_Tests_MOC]]",
            "- [[Standards_MOC]]",
            "- [[DRBG_Mechanisms_MOC]]",
            "- [[Seed_and_State_MOC]]",
            "- [[Assurance_MOC]]",
            "- [[11_Crosswalks/MEGA_to_SP800-90B_Mapping|MEGA to SP 800-90B Mapping]]",
            "- [[11_Crosswalks/SP800-90A_to_SP800-90B_Mapping|SP 800-90A to SP 800-90B Mapping]]",
            "- [[11_Crosswalks/MEGA_to_SP800-90A_Mapping|MEGA to SP 800-90A Mapping]]",
            "- [[11_Crosswalks/DRBG_Mechanism_Crosswalk|DRBG Mechanism Crosswalk]]",
            "- [[11_Crosswalks/Inputs_Seeding_and_State_Crosswalk|Inputs, Seeding and State Crosswalk]]",
            "- [[11_Crosswalks/Prediction_and_Backtracking_Crosswalk|Prediction and Backtracking Crosswalk]]",
            "- [[11_Crosswalks/Health_Testing_Crosswalk|Health Testing Crosswalk]]",
        ]
    )
    write_note("00_Home/Home.md", "\n".join(home_lines))

    methodology_map_lines = yaml_lines(
        {
            "id": "methodology-map",
            "title": "Methodology Map",
            "type": "dashboard",
            "source_document": "MEGA",
            "source_file": "mega.pdf",
            "page_start": 1,
            "page_end": 143,
            "section_refs": [],
            "requirement_ids": [],
            "task_ids": [],
            "test_ids": [],
            "note_ids": [],
            "aliases": [],
            "tags": ["mega", "dashboard"],
            "status": "grounded",
            "needs_review": False,
            "explicit_relations_verified": True,
        }
    )
    methodology_map_lines.extend(
        [
            "",
            "# Methodology Map",
            "",
            "## Global Methodology Graph",
            *global_mermaid,
            "",
            "## Evaluation Workflow",
            *workflow_mermaid,
            "",
            "## RNG Stage Flow",
            *stage_mermaid,
            "",
            "## Standards Alignment",
            *standards_mermaid,
            "",
            "## Evidence",
            f"- Primary methodology evidence: {wiki(node_by_id[methodology_id]['evidence_ids'][0])}",
        ]
    )
    write_note("00_Home/Methodology_Map.md", "\n".join(methodology_map_lines))

    schema_lines = yaml_lines(
        {
            "id": "graph-schema",
            "title": "Graph Schema",
            "type": "dashboard",
            "source_document": "MEGA",
            "source_file": "mega.pdf",
            "page_start": 1,
            "page_end": 143,
            "section_refs": [],
            "requirement_ids": [],
            "task_ids": [],
            "test_ids": [],
            "note_ids": [],
            "aliases": [],
            "tags": ["mega", "dashboard"],
            "status": "grounded",
            "needs_review": False,
            "explicit_relations_verified": True,
        }
    )
    schema_lines.extend(
        [
            "",
            "# Graph Schema",
            "",
            "## Node Type Counts",
            *[f"- `{node_type}`: `{count}`" for node_type, count in sorted(counts.items())],
            "",
            "## Relation Type Counts",
            *[f"- `{relation}`: `{count}`" for relation, count in sorted(Counter(edge['type'] for edge in edges).items())],
            "",
            "## Schema Sketch",
            "```mermaid",
            "graph LR",
            "    M[\"methodology\"] --> C[\"functionality_class\"]",
            "    C --> I[\"input\"]",
            "    C --> R[\"requirement\"]",
            "    C --> T[\"evaluation_task\"]",
            "    T --> X[\"evaluation_test\"]",
            "    X --> E[\"evidence_chunk\"]",
            "    C --> K[\"component / model / property\"]",
            "    M --> S[\"standard / reference\"]",
            "```",
            "",
            "## Evidence",
            f"- Primary methodology evidence: {wiki(node_by_id[methodology_id]['evidence_ids'][0])}",
        ]
    )
    write_note("00_Home/Graph_Schema.md", "\n".join(schema_lines))

    open_question_lines = yaml_lines(
        {
            "id": "open-questions",
            "title": "Open Questions",
            "type": "dashboard",
            "source_document": "MEGA",
            "source_file": "mega.pdf",
            "page_start": 1,
            "page_end": 143,
            "section_refs": [],
            "requirement_ids": [],
            "task_ids": [],
            "test_ids": [],
            "note_ids": [],
            "aliases": [],
            "tags": ["mega", "dashboard"],
            "status": "grounded",
            "needs_review": False,
            "explicit_relations_verified": True,
        }
    )
    needs_review_nodes = [node for node in nodes if node.get("needs_review")]
    open_question_lines.extend(
        [
            "",
            "# Open Questions",
            "",
            "## Reported Ambiguities",
            *([f"- {item}" for item in summary.get("open_questions", [])] or ["- No unresolved ambiguities were recorded by the build pipeline."]),
            "",
            "## Crosswalk Review",
            *([f"- {item['source']} -> {item['relation']} -> {item['target']}: {item['notes']}" for item in summary.get("uncertain_mappings", [])] or ["- No cross-document mappings are marked for extra human review."]),
            "",
            "## Nodes Marked For Review",
            *([f"- {wiki(node['id'])}: {trim_text(node.get('content', ''), 180)}" for node in needs_review_nodes] or ["- No nodes are marked with `needs_review: true`."]),
            "",
            "## Evidence",
            f"- Methodology evidence anchor: {wiki(node_by_id[methodology_id]['evidence_ids'][0])}",
        ]
    )
    write_note("00_Home/Open_Questions.md", "\n".join(open_question_lines))

    navigation_lines = yaml_lines(
        {
            "id": "navigation-moc",
            "title": "Navigation MOC",
            "type": "dashboard",
            "source_document": "MEGA",
            "source_file": "mega.pdf",
            "page_start": 1,
            "page_end": 143,
            "section_refs": [],
            "requirement_ids": [],
            "task_ids": [],
            "test_ids": [],
            "note_ids": [],
            "aliases": [],
            "tags": ["mega", "dashboard"],
            "status": "grounded",
            "needs_review": False,
            "explicit_relations_verified": True,
        }
    )
    navigation_lines.extend(
        [
            "",
            "# Navigation MOC",
            "",
            "- [[Home]]",
            "- [[MEGA]]",
            "- [[Methodology_MOC]]",
            "- [[Functionality_Classes_MOC]]",
            "- [[SP800-90B_MOC]]",
            "- [[SP_800-90A_MOC]]",
            "- [[Glossary_MOC]]",
            "- [[Inputs_MOC]]",
            "- [[Requirements_MOC]]",
            "- [[Evaluation_Tasks_MOC]]",
            "- [[Evaluation_Tests_MOC]]",
            "- [[Standards_MOC]]",
            "- [[DRBG_Mechanisms_MOC]]",
            "- [[Seed_and_State_MOC]]",
            "- [[Assurance_MOC]]",
            "- [[PTRNG_MOC]]",
            "- [[HPTRNG_MOC]]",
            "- [[NPTRNG_MOC]]",
            "- [[DRNG_MOC]]",
            "- [[EDRNG_MOC]]",
            "- [[11_Crosswalks/MEGA_to_SP800-90B_Mapping|MEGA to SP 800-90B Mapping]]",
            "- [[11_Crosswalks/SP800-90A_to_SP800-90B_Mapping|SP 800-90A to SP 800-90B Mapping]]",
            "- [[11_Crosswalks/MEGA_to_SP800-90A_Mapping|MEGA to SP 800-90A Mapping]]",
            "- [[11_Crosswalks/DRBG_Mechanism_Crosswalk|DRBG Mechanism Crosswalk]]",
            "- [[11_Crosswalks/Inputs_Seeding_and_State_Crosswalk|Inputs, Seeding and State Crosswalk]]",
            "- [[11_Crosswalks/Prediction_and_Backtracking_Crosswalk|Prediction and Backtracking Crosswalk]]",
            "- [[11_Crosswalks/Health_Testing_Crosswalk|Health Testing Crosswalk]]",
        ]
    )
    write_note("00_Home/Navigation_MOC.md", "\n".join(navigation_lines))

    def write_moc(name: str, title: str, sections: list[str], evidence_node_id: str) -> None:
        lines = yaml_lines(
            {
                "id": safe_slug(name, sep="-").lower(),
                "title": title,
                "type": "moc",
                "source_document": "MEGA",
                "source_file": "mega.pdf",
                "page_start": 1,
                "page_end": 143,
                "section_refs": [],
                "requirement_ids": [],
                "task_ids": [],
                "test_ids": [],
                "note_ids": [],
                "aliases": [],
                "tags": ["mega", "moc"],
                "status": "grounded",
                "needs_review": False,
                "explicit_relations_verified": True,
            }
        )
        lines.extend(["", f"# {title}", ""])
        lines.extend(sections)
        lines.extend(["", "## Evidence", f"- Evidence anchor: {wiki(evidence_node_id)}"])
        write_note(f"13_MOCs/{name}.md", "\n".join(lines))

    write_moc(
        "Methodology_MOC",
        "Methodology MOC",
        [
            f"- Methodology note: {wiki(methodology_id)}",
            "- Section notes:",
            *[f"- {wiki(node['id'])}" for node in nodes if node["type"] in {"section", "annex"} and node["title"].startswith(("1 ", "2 ", "3 ", "4 ", "5 ", "6 ", "7 ", "8 "))],
        ],
        node_by_id[methodology_id]["evidence_ids"][0],
    )
    write_moc(
        "Functionality_Classes_MOC",
        "Functionality Classes MOC",
        [f"- {wiki(node_id)}" for node_id in class_ids],
        node_by_id[methodology_id]["evidence_ids"][0],
    )
    glossary_node_ids = [node["id"] for node in nodes if node["type"] in {"concept", "property", "procedure", "function", "model", "parameter_set", "term_alias", "mechanism", "state_component", "boundary", "security_property"}]
    write_moc("Glossary_MOC", "Glossary MOC", [f"- {wiki(node_id)}" for node_id in glossary_node_ids], node_by_id[methodology_id]["evidence_ids"][0])
    write_moc("Inputs_MOC", "Inputs MOC", [f"- {wiki(node_id)}" for node_id in input_ids], node_by_id[input_ids[0]]["evidence_ids"][0] if input_ids else node_by_id[methodology_id]["evidence_ids"][0])

    req_sections = []
    for class_title in class_titles:
        req_sections.append(f"## {class_title}")
        class_reqs = [node["id"] for node in nodes if node["type"] == "requirement" and node.get("owner_class") == class_title]
        req_sections.extend([f"- {wiki(node_id)}" for node_id in class_reqs] or ["- None recorded."])
    write_moc("Requirements_MOC", "Requirements MOC", req_sections, node_by_id[requirement_ids[0]]["evidence_ids"][0] if requirement_ids else node_by_id[methodology_id]["evidence_ids"][0])

    task_sections = []
    for class_title in class_titles:
        task_sections.append(f"## {class_title}")
        class_tasks = [node["id"] for node in nodes if node["type"] == "evaluation_task" and node.get("owner_class") == class_title]
        task_sections.extend([f"- {wiki(node_id)}" for node_id in class_tasks] or ["- None recorded."])
    write_moc("Evaluation_Tasks_MOC", "Evaluation Tasks MOC", task_sections, node_by_id[task_ids[0]]["evidence_ids"][0] if task_ids else node_by_id[methodology_id]["evidence_ids"][0])

    test_sections = []
    for class_title in class_titles:
        test_sections.append(f"## {class_title}")
        class_tests = [node["id"] for node in nodes if node["type"] == "evaluation_test" and node.get("owner_class") == class_title]
        test_sections.extend([f"- {wiki(node_id)}" for node_id in class_tests] or ["- None recorded."])
    write_moc("Evaluation_Tests_MOC", "Evaluation Tests MOC", test_sections, node_by_id[test_ids[0]]["evidence_ids"][0] if test_ids else node_by_id[methodology_id]["evidence_ids"][0])
    write_moc("Standards_MOC", "Standards MOC", [f"- {wiki(node_id)}" for node_id in standard_ids], node_by_id[standard_ids[0]]["evidence_ids"][0] if standard_ids else node_by_id[methodology_id]["evidence_ids"][0])
    if sp_document_id:
        sp_sections = [
            f"- Source document: {wiki(sp_document_id)}",
            "",
            "## Sections",
            *([f"- {wiki(node_id)}" for node_id in sp_section_ids] or ["- None recorded."]),
            "",
            "## Concepts",
            *([f"- {wiki(node_id)}" for node_id in sp_concept_ids] or ["- None recorded."]),
        ]
        write_moc("SP800-90B_MOC", "SP 800-90B MOC", sp_sections, node_by_id[sp_document_id]["evidence_ids"][0])
    if sp90a_document_id:
        sp90a_sections = [
            f"- Source document: {wiki(sp90a_document_id)}",
            "",
            "## Sections and Appendices",
            *([f"- {wiki(node_id)}" for node_id in sp90a_section_ids] or ["- None recorded."]),
            "",
            "## Core Concepts",
            *([f"- {wiki(node_id)}" for node_id in sp90a_concept_ids] or ["- None recorded."]),
            "",
            "## Graph",
            "```mermaid",
            "graph TD",
            "    DOC[\"SP 800-90A\"] --> DRBG[\"DRBG\"]",
            "    DRBG --> MECH[\"DRBG Mechanism\"]",
            "    MECH --> HASH[\"Hash_DRBG\"]",
            "    MECH --> HMAC[\"HMAC_DRBG\"]",
            "    MECH --> CTR[\"CTR_DRBG\"]",
            "```",
        ]
        write_moc("SP_800-90A_MOC", "SP 800-90A MOC", sp90a_sections, node_by_id[sp90a_document_id]["evidence_ids"][0])
        drbg_mechanism_nodes = [node["id"] for node in nodes if node.get("source_document") == "SP 800-90A Rev. 1" and node["type"] in {"mechanism", "function"} and node["title"] in {"DRBG Mechanism", "Hash_DRBG", "HMAC_DRBG", "CTR_DRBG", "Hash_df", "Block_Cipher_df", "BCC", "Block_Encrypt", "HMAC_DRBG_Update", "CTR_DRBG_Update"}]
        write_moc(
            "DRBG_Mechanisms_MOC",
            "DRBG Mechanisms MOC",
            [
                "## Mechanism Graph",
                "```mermaid",
                "graph TD",
                "    DRBGM[\"DRBG Mechanism\"] --> HASH[\"Hash_DRBG\"]",
                "    DRBGM --> HMAC[\"HMAC_DRBG\"]",
                "    DRBGM --> CTR[\"CTR_DRBG\"]",
                "    HASH --> HDF[\"Hash_df\"]",
                "    HMAC --> HUPD[\"HMAC_DRBG_Update\"]",
                "    CTR --> CDF[\"Block_Cipher_df\"]",
                "    CTR --> CUPD[\"CTR_DRBG_Update\"]",
                "    CDF --> BCC[\"BCC\"]",
                "    BCC --> BE[\"Block_Encrypt\"]",
                "```",
                "",
                "## Notes",
                *([f"- {wiki(node_id)}" for node_id in drbg_mechanism_nodes] or ["- None recorded."]),
            ],
            node_by_id[sp90a_document_id]["evidence_ids"][0],
        )
        seed_state_nodes = [node["id"] for node in nodes if node.get("source_document") == "SP 800-90A Rev. 1" and node["title"] in {"Entropy Input", "Nonce", "Personalization String", "Additional Input", "Seed", "Seed Material", "Seed Period", "Seedlife", "Internal State", "Working State", "Fresh Entropy", "Randomness Source", "DRBG Mechanism Boundary", "Distributed DRBG Mechanism Sub-Boundary", "Secure Channel"}]
        write_moc(
            "Seed_and_State_MOC",
            "Seed and State MOC",
            [
                "## Seed and State Graph",
                "```mermaid",
                "graph TD",
                "    RS[\"Randomness Source\"] --> EI[\"Entropy Input\"]",
                "    EI --> SEED[\"Seed\"]",
                "    NONCE[\"Nonce\"] --> SEED",
                "    PS[\"Personalization String\"] --> SEED",
                "    SEED --> IS[\"Internal State\"]",
                "    IS --> WS[\"Working State\"]",
                "```",
                "",
                "## Notes",
                *([f"- {wiki(node_id)}" for node_id in seed_state_nodes] or ["- None recorded."]),
            ],
            node_by_id[sp90a_document_id]["evidence_ids"][0],
        )
        assurance_nodes = [node["id"] for node in nodes if node.get("source_document") == "SP 800-90A Rev. 1" and node["title"] in {"Minimal Documentation Requirements", "Implementation Validation Testing", "Health Testing", "Known Answer Testing", "Instantiate Testing", "Generate Testing", "Reseed Testing", "Uninstantiate Testing", "Error Handling", "Catastrophic Error", "Error State"}]
        write_moc(
            "Assurance_MOC",
            "Assurance MOC",
            [
                "## Assurance Graph",
                "```mermaid",
                "graph TD",
                "    IVT[\"Implementation Validation Testing\"] --> HT[\"Health Testing\"]",
                "    HT --> KAT[\"Known Answer Testing\"]",
                "    KAT --> IF[\"Instantiate Function\"]",
                "    KAT --> GF[\"Generate Function\"]",
                "    KAT --> RF[\"Reseed Function\"]",
                "    EH[\"Error Handling\"] --> CE[\"Catastrophic Error\"]",
                "    CE --> ES[\"Error State\"]",
                "```",
                "",
                "## Notes",
                *([f"- {wiki(node_id)}" for node_id in assurance_nodes] or ["- None recorded."]),
            ],
            node_by_id[sp90a_document_id]["evidence_ids"][0],
        )

    for class_title in class_titles:
        class_node = next(node for node in nodes if node["title"] == class_title)
        class_requirements = [node for node in nodes if node["type"] == "requirement" and node.get("owner_class") == class_title]
        class_tasks = [node for node in nodes if node["type"] == "evaluation_task" and node.get("owner_class") == class_title]
        class_tests = [node for node in nodes if node["type"] == "evaluation_test" and node.get("owner_class") == class_title]
        class_inputs = [node for node in nodes if node["type"] == "input" and node.get("owner_class") == class_title]
        class_components = [edge["target"] for edge in outgoing[class_node["id"]] if edge["type"] in {"has_component", "has_model", "has_property", "has_procedure", "has_function"}]
        mermaid_lines = ["```mermaid", "graph TD", f"    {mermaid_id(class_title)}[\"{class_title}\"]"]
        for node in class_inputs[:6]:
            mermaid_lines.append(f"    {mermaid_id(class_title)} --> {mermaid_id(node['title'])}[\"{node['title']}\"]")
        for node in class_tasks[:6]:
            mermaid_lines.append(f"    {mermaid_id(class_title)} --> {mermaid_id(node['title'])}[\"{node['title']}\"]")
        for node in class_tests[:8]:
            mermaid_lines.append(f"    {mermaid_id(node.get('owner_class') or class_title)} --> {mermaid_id(node['title'])}[\"{node['title']}\"]")
        for node_id in class_components[:8]:
            mermaid_lines.append(f"    {mermaid_id(class_title)} --> {mermaid_id(node_by_id[node_id]['title'])}[\"{node_by_id[node_id]['title']}\"]")
        mermaid_lines.append("```")
        sections = [
            f"- Class note: {wiki(class_node['id'])}",
            "",
            "## Class Graph",
            *mermaid_lines,
            "",
            "## Inputs",
            *([f"- {wiki(node['id'])}" for node in class_inputs] or ["- None recorded."]),
            "",
            "## Requirements",
            *([f"- {wiki(node['id'])}" for node in class_requirements] or ["- None recorded."]),
            "",
            "## Evaluation Tasks",
            *([f"- {wiki(node['id'])}" for node in class_tasks] or ["- None recorded."]),
            "",
            "## Evaluation Tests",
            *([f"- {wiki(node['id'])}" for node in class_tests] or ["- None recorded."]),
        ]
        write_moc(f"{class_title.split('-')[1]}_MOC", f"{class_title} MOC", sections, class_node["evidence_ids"][0])

    if sp_document_id or sp90a_document_id:
        crosswalk_edges = [
            edge
            for edge in edges
            if node_by_id[edge["source"]]["source_document"] != node_by_id[edge["target"]]["source_document"]
            and edge["type"] in {"maps_to", "inspired_by", "partially_equivalent_to", "related_to", "references", "is_distinct_from", "depends_on"}
        ]

        def edge_docs(edge: dict) -> set[str]:
            return {node_by_id[edge["source"]]["source_document"], node_by_id[edge["target"]]["source_document"]}

        def crosswalk_note(
            name: str,
            title: str,
            selected_edges: list[dict],
            intro: list[str],
            distinction_notes: list[str],
            source_document: str,
            source_file: str,
        ) -> None:
            mapping_edges = [edge for edge in selected_edges if edge["type"] != "is_distinct_from"]
            distinction_edges = [edge for edge in selected_edges if edge["type"] == "is_distinct_from"]
            lines = yaml_lines(
                {
                    "id": safe_slug(name, sep="-").lower(),
                    "title": title,
                    "type": "crosswalk_note",
                    "source_document": source_document,
                    "source_file": source_file,
                    "page_start": 1,
                    "page_end": 1,
                    "section_refs": [],
                    "requirement_ids": [],
                    "task_ids": [],
                    "test_ids": [],
                    "note_ids": [],
                    "aliases": [],
                    "tags": ["crosswalk"],
                    "status": "grounded",
                    "needs_review": False,
                    "explicit_relations_verified": True,
                }
            )
            lines.extend(["", f"# {title}", ""])
            lines.extend(intro)
            lines.extend(["", "## Documented Mappings"])
            if mapping_edges:
                for edge in mapping_edges:
                    evidence_links = [wiki(ev_id) for ev_id in edge.get("evidence_ids", []) if ev_id in note_index]
                    lines.append(
                        f"- {wiki(edge['source'])} -> `{edge['type']}` -> {wiki(edge['target'])} | Evidence: {relation_line(evidence_links)}"
                    )
            else:
                lines.append("- None recorded.")
            lines.extend(["", "## Documented Distinctions"])
            if distinction_edges:
                for edge in distinction_edges:
                    evidence_links = [wiki(ev_id) for ev_id in edge.get("evidence_ids", []) if ev_id in note_index]
                    lines.append(
                        f"- {wiki(edge['source'])} -> `{edge['type']}` -> {wiki(edge['target'])} | Evidence: {relation_line(evidence_links)}"
                    )
            else:
                lines.extend([f"- {item}" for item in distinction_notes] or ["- None recorded."])
            lines.extend(["", "## Evidence"])
            evidence_ids = []
            for edge in selected_edges:
                evidence_ids.extend(edge.get("evidence_ids", []))
            lines.append(f"- {relation_line([wiki(ev_id) for ev_id in dict.fromkeys(evidence_ids) if ev_id in note_index])}")
            write_note(f"11_Crosswalks/{name}.md", "\n".join(lines))

        mega_90b_edges = [edge for edge in crosswalk_edges if edge_docs(edge) == {"MEGA", "SP 800-90B"}]
        mega_90a_edges = [edge for edge in crosswalk_edges if edge_docs(edge) == {"MEGA", "SP 800-90A Rev. 1"}]
        a90_b90_edges = [edge for edge in crosswalk_edges if edge_docs(edge) == {"SP 800-90A Rev. 1", "SP 800-90B"}]

        drbg_edges = [
            edge
            for edge in crosswalk_edges
            if any(term in node_by_id[edge["source"]]["title"] or term in node_by_id[edge["target"]]["title"] for term in ["DRBG", "CCN-DRNG", "CCN-EDRNG", "Post-Processing Component"])
        ]
        inputs_state_edges = [
            edge
            for edge in crosswalk_edges
            if any(
                term in node_by_id[edge["source"]]["title"] or term in node_by_id[edge["target"]]["title"]
                for term in ["Entropy Input", "Randomness Source", "Seed", "Seed Material", "Nonce", "Personalization String", "Additional Input", "Internal State", "Working State", "Entropy Source Output", "I_90A"]
            )
        ]
        prediction_edges = [
            edge
            for edge in crosswalk_edges
            if any(
                term in node_by_id[edge["source"]]["title"] or term in node_by_id[edge["target"]]["title"]
                for term in ["Prediction Resistance", "Backtracking Resistance", "Forward Secrecy", "Backward Secrecy", "Fresh Entropy"]
            )
        ]
        health_edges = [
            edge
            for edge in crosswalk_edges
            if any(
                term in node_by_id[edge["source"]]["title"] or term in node_by_id[edge["target"]]["title"]
                for term in ["Health Testing", "Health Tests", "Known Answer Testing", "Start-Up Test", "Start-up testing", "Online Test", "Continuous test", "Total Failure Test"]
            )
        ]

        crosswalk_note(
            "MEGA_to_SP800-90B_Mapping",
            "MEGA to SP 800-90B Mapping",
            mega_90b_edges,
            [
                "## Scope",
                f"- MEGA anchor: {wiki(methodology_id)}",
                f"- SP 800-90B anchor: {wiki(sp_document_id)}",
            ],
            [
                "MEGA stage terms such as raw random signal and raw random numbers are preserved separately from SP 800-90B raw data terminology.",
            ],
            "MEGA / SP 800-90B",
            "mega.pdf; NIST.SP.800-90B.pdf",
        )
        crosswalk_note(
            "SP800-90A_to_SP800-90B_Mapping",
            "SP 800-90A to SP 800-90B Mapping",
            a90_b90_edges,
            [
                "## Scope",
                f"- SP 800-90A anchor: {wiki(sp90a_document_id) if sp90a_document_id else 'Not available'}",
                f"- SP 800-90B anchor: {wiki(sp_document_id) if sp_document_id else 'Not available'}",
                "",
                "## Graph",
                "```mermaid",
                "graph TD",
                "    A90[\"SP 800-90A\"] --> RS[\"Randomness Source\"]",
                "    B90[\"SP 800-90B\"] --> ES[\"Entropy Source\"]",
                "    RS -. maps_to .-> ES",
                "```",
            ],
            [
                "SP 800-90A randomness source is kept distinct from SP 800-90B entropy source, because 90A allows the source to be an entropy source or an RBG.",
                "SP 800-90A health testing is kept distinct from SP 800-90B health tests, because 90A addresses DRBG assurance while 90B addresses entropy-source behavior.",
            ],
            "SP 800-90A Rev. 1 / SP 800-90B",
            "NIST.SP.800-90Ar1.pdf; NIST.SP.800-90B.pdf",
        )
        crosswalk_note(
            "MEGA_to_SP800-90A_Mapping",
            "MEGA to SP 800-90A Mapping",
            mega_90a_edges,
            [
                "## Scope",
                f"- MEGA anchor: {wiki(methodology_id)}",
                f"- SP 800-90A anchor: {wiki(sp90a_document_id) if sp90a_document_id else 'Not available'}",
                "",
                "## Graph",
                "```mermaid",
                "graph TD",
                "    MEGA[\"MEGA\"] --> DRNG[\"CCN-DRNG / CCN-EDRNG\"]",
                "    A90[\"SP 800-90A\"] --> DRBG[\"DRBG\"]",
                "    DRNG -. related .-> DRBG",
                "```",
            ],
            [
                "MEGA forward secrecy is not silently merged with SP 800-90A prediction resistance.",
                "MEGA backward secrecy is not silently merged with SP 800-90A backtracking resistance.",
            ],
            "MEGA / SP 800-90A Rev. 1",
            "mega.pdf; NIST.SP.800-90Ar1.pdf",
        )
        crosswalk_note(
            "DRBG_Mechanism_Crosswalk",
            "DRBG Mechanism Crosswalk",
            drbg_edges,
            [
                "## Scope",
                "- Links between the MEGA DRNG/EDRNG layer, the SP 800-90A DRBG mechanism layer, and the SP 800-90B entropy-source layer.",
            ],
            [
                "MEGA post-processing is not globally equated with the SP 800-90A DRBG mechanism, even though a DRBG mechanism can realize post-processing in some MEGA constructions.",
            ],
            "MEGA / SP 800-90A Rev. 1 / SP 800-90B",
            "mega.pdf; NIST.SP.800-90Ar1.pdf; NIST.SP.800-90B.pdf",
        )
        crosswalk_note(
            "Inputs_Seeding_and_State_Crosswalk",
            "Inputs, Seeding and State Crosswalk",
            inputs_state_edges,
            [
                "## Scope",
                "- Tracks entropy input, seed material, additional input, state, and randomness-source concepts across the documents.",
            ],
            [
                "SP 800-90A entropy input is not merged with SP 800-90B raw data; the crosswalk uses entropy-source output instead.",
            ],
            "MEGA / SP 800-90A Rev. 1 / SP 800-90B",
            "mega.pdf; NIST.SP.800-90Ar1.pdf; NIST.SP.800-90B.pdf",
        )
        crosswalk_note(
            "Prediction_and_Backtracking_Crosswalk",
            "Prediction and Backtracking Crosswalk",
            prediction_edges,
            [
                "## Scope",
                "- Conservative mappings between SP 800-90A prediction/backtracking resistance and the MEGA secrecy properties.",
            ],
            [
                "MEGA forward secrecy is preserved as distinct from SP 800-90A prediction resistance.",
                "MEGA backward secrecy is preserved as distinct from SP 800-90A backtracking resistance.",
            ],
            "MEGA / SP 800-90A Rev. 1",
            "mega.pdf; NIST.SP.800-90Ar1.pdf",
        )
        crosswalk_note(
            "Health_Testing_Crosswalk",
            "Health Testing Crosswalk",
            health_edges,
            [
                "## Scope",
                "- Distinguishes MEGA health-test concepts, SP 800-90A DRBG assurance health testing, and SP 800-90B entropy-source health tests.",
            ],
            [
                "SP 800-90A health testing is preserved as a DRBG-assurance concept.",
                "SP 800-90B health tests are preserved as entropy-source and noise-source behavioral tests.",
            ],
            "MEGA / SP 800-90A Rev. 1 / SP 800-90B",
            "mega.pdf; NIST.SP.800-90Ar1.pdf; NIST.SP.800-90B.pdf",
        )

    vault_index = {
        "generated_note_count": len(list(vault_dir.rglob("*.md"))),
        "notes": note_index,
        "home_files": sorted(HOME_FILES),
    }
    (intermediate_dir / "vault_index.json").write_text(json.dumps(vault_index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    readme_lines = [
        "# MEGA Knowledge Graph",
        "",
        "This repository contains a fully linked Obsidian vault and typed knowledge graph extracted from `mega.pdf`, `NIST.SP.800-90B.pdf`, and `NIST.SP.800-90Ar1.pdf`.",
        "",
        "## Outputs",
        f"- Graph nodes / edges: `{summary['node_count']}` / `{summary['edge_count']}`",
        f"- Requirements: `{summary['requirement_count']}`",
        f"- Evaluation tasks: `{summary['task_count']}`",
        f"- Evaluation tests: `{summary['test_count']}`",
        f"- Notes: `{summary['note_count']}`",
        f"- SP 800-90B nodes / edges: `{summary.get('sp80090b_new_node_count', 0)}` / `{summary.get('sp80090b_new_edge_count', 0)}`",
        f"- SP 800-90A nodes / edges: `{summary.get('sp80090a_new_node_count', 0)}` / `{summary.get('sp80090a_new_edge_count', 0)}`",
        f"- Cross-document mappings: `{summary.get('cross_document_mapping_count', 0)}`",
        "",
        "## Key Locations",
        "- `vault/`: Obsidian-ready Markdown vault",
        "- `graph/`: JSON and CSV graph exports plus ontology files",
        "- `data/extracted_text/`: page-level PDF extraction",
        "- `data/intermediate/`: parsed entities, build summary, integration report, validation report, vault index",
        "- `scripts/`: reproducible build scripts",
        "",
        "## Use In Obsidian",
        "Open the `vault/` directory as an Obsidian vault. Start from `vault/00_Home/Home.md`.",
        "",
        "## Source Of Truth",
        "Only `mega.pdf`, `NIST.SP.800-90B.pdf`, and `NIST.SP.800-90Ar1.pdf` are used as authoritative sources. Cross-document mappings are preserved explicitly rather than merged by default, and ambiguities remain in `vault/00_Home/Open_Questions.md`, `ASSUMPTIONS_AND_LIMITATIONS.md`, `data/intermediate/sp80090b_integration_report.md`, and `data/intermediate/sp80090a_integration_report.md`.",
    ]
    (root / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")

    build_instructions = [
        "# Build Instructions",
        "",
        "Run the pipeline from the `MEGA_Knowledge_Graph/` directory:",
        "",
        "```bash",
        "python3 scripts/extract_pdf.py",
        "python3 scripts/build_graph.py",
        "python3 scripts/build_obsidian_vault.py",
        "python3 scripts/validate_graph.py",
        "```",
        "",
        "Artifacts are written in place under `data/`, `graph/`, and `vault/`.",
    ]
    (root / "BUILD_INSTRUCTIONS.md").write_text("\n".join(build_instructions) + "\n", encoding="utf-8")

    limitations = [
        "# Assumptions And Limitations",
        "",
        "- The build uses only the content of `mega.pdf`, `NIST.SP.800-90B.pdf`, and `NIST.SP.800-90Ar1.pdf` and does not enrich from external sources.",
        "- PDF layout extraction is based on `pdftotext -layout`, so table cells and mathematical glyphs may be normalized imperfectly.",
        "- Cross-document mappings prefer `maps_to`, `inspired_by`, `related_to`, or `partially_equivalent_to` rather than automatic equivalence.",
        "- Every unresolved ambiguity is preserved rather than resolved by external knowledge.",
        "",
        "## Open Questions",
        *[f"- {item}" for item in summary.get("open_questions", [])],
        *([f"- Mapping review: {item['source']} -> {item['relation']} -> {item['target']}" for item in summary.get("uncertain_mappings", [])] or []),
    ]
    (root / "ASSUMPTIONS_AND_LIMITATIONS.md").write_text("\n".join(limitations) + "\n", encoding="utf-8")

    print(
        json.dumps(
            {
                "vault_notes": len(list(vault_dir.rglob("*.md"))),
                "home_files": len(list((vault_dir / "00_Home").glob("*.md"))),
                "moc_files": len(list((vault_dir / "13_MOCs").glob("*.md"))),
                "root_docs": 3,
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
