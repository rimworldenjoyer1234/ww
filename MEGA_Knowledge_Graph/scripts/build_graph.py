#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path


FUNCTIONALITY_CLASSES = [
    "CCN-PTRNG",
    "CCN-HPTRNG",
    "CCN-NPTRNG",
    "CCN-DRNG",
    "CCN-EDRNG",
]

MANDATORY_RELATION_TYPES = [
    "defines",
    "has_section",
    "has_glossary_term",
    "has_class",
    "has_component",
    "has_subcomponent",
    "has_model",
    "has_parameter_set",
    "has_property",
    "has_procedure",
    "has_input",
    "has_requirement",
    "has_task",
    "has_test",
    "has_note",
    "has_table",
    "has_figure",
    "includes",
    "uses",
    "depends_on",
    "requires",
    "requires_input",
    "supports",
    "aligned_with",
    "based_on",
    "composed_of",
    "feeds",
    "outputs",
    "transforms",
    "tracks",
    "constrains",
    "tailored_to",
    "validated_by",
    "tested_by",
    "described_in",
    "evidenced_by",
    "references",
    "same_as",
    "alias_of",
    "part_of",
    "related_to",
]

EXTRA_RELATION_TYPES = [
    "has_function",
    "has_mechanism",
    "has_state_component",
    "has_boundary",
    "updates",
    "may_coincide_with",
    "uses_postprocessing",
    "constrained_by",
    "validates",
    "summarizes",
    "traces",
    "maps_to",
    "inspired_by",
    "partially_equivalent_to",
    "reseeds_with",
    "produces",
    "protects",
    "is_distinct_from",
    "may_depend_on",
    "may_use",
    "tests",
    "leads_to",
]

ALL_RELATION_TYPES = sorted(set(MANDATORY_RELATION_TYPES + EXTRA_RELATION_TYPES))

EXTRA_NODE_TYPES = [
    "section",
    "function",
    "mechanism",
    "state_component",
    "boundary",
    "security_property",
    "crosswalk_note",
]

ALL_NODE_TYPES = [
    "methodology",
    "document",
    "functionality_class",
    "concept",
    "component",
    "subcomponent",
    "model",
    "parameter_set",
    "procedure",
    "property",
    "input",
    "requirement",
    "evaluation_task",
    "evaluation_test",
    "note",
    "table",
    "figure",
    "standard",
    "reference",
    "evidence_chunk",
    "annex",
    "term_alias",
    *EXTRA_NODE_TYPES,
]

PARAMETER_SET_TITLES = {
    "Set A_good": ("A_good", ["Set A_good"]),
    "Set A_bad": ("A_bad", ["Set A_bad"]),
    "Set A_real": ("A_real", ["Set A_real"]),
}

PROPERTY_TITLES = {
    "Backward Secrecy",
    "Enhanced Backward Secrecy",
    "Enhanced Forward Secrecy",
    "Forward Secrecy",
    "Security Strength",
    "Statistical Inconspicuousness",
}

PROCEDURE_TITLES = {
    "Seeding Procedure",
    "Reseeding Procedure",
}

FUNCTION_TITLES = {
    "State Transition Function",
    "Output Function",
}

COMPONENT_TITLES = {
    "Analog Noise Source",
    "Digitizer",
    "Noise Source",
    "Entropy Pool",
    "Entropy Counter",
    "Mixing Function",
    "Internal State",
    "Effective Internal State",
    "Post-Processing Component",
    "Health Tests",
    "DRNG Component",
}

MODEL_TITLES = {
    "Analog Stochastic Model",
    "Digital Stochastic Model",
    "DRNG Formal Model",
    "Stochastic Model",
}

REQUIRED_SEEDED_ENTITIES = [
    ("Analog Noise Source", "component"),
    ("Digitizer", "component"),
    ("Noise Source", "component"),
    ("Post-Processing Component", "component"),
    ("Health Tests", "component"),
    ("Start-Up Test", "concept"),
    ("Online Test", "concept"),
    ("Total Failure Test", "concept"),
    ("Failure Mode Analysis", "concept"),
    ("Intermediate Random Numbers", "concept"),
    ("Internal Random Numbers", "concept"),
    ("Raw Random Numbers", "concept"),
    ("Raw Random Signal", "concept"),
    ("Analog Stochastic Model", "model"),
    ("Digital Stochastic Model", "model"),
    ("DRNG Formal Model", "model"),
    ("Entropy Pool", "component"),
    ("Entropy Counter", "component"),
    ("Mixing Function", "component"),
    ("Non-Physical Noise Source", "concept"),
    ("Seeding Procedure", "procedure"),
    ("Reseeding Procedure", "procedure"),
    ("State Transition Function", "function"),
    ("Output Function", "function"),
    ("Forward Secrecy", "property"),
    ("Backward Secrecy", "property"),
    ("Enhanced Backward Secrecy", "property"),
    ("Enhanced Forward Secrecy", "property"),
    ("Statistical Inconspicuousness", "property"),
    ("High-Entropy Additional Input", "concept"),
    ("Compression Rate", "concept"),
    ("Fresh Entropy", "concept"),
    ("Seed Material", "concept"),
    ("Additional Input", "concept"),
    ("Operational Conditions", "concept"),
    ("Operational Environment", "concept"),
    ("Environmental Conditions", "concept"),
    ("Security Strength", "property"),
    ("A_good", "parameter_set"),
    ("A_bad", "parameter_set"),
    ("A_real", "parameter_set"),
]

REQUIRED_STANDARD_NAMES = [
    "CCN-MEMeC",
    "AIS-20",
    "AIS-31",
    "SP 800-90A",
    "SP 800-90B",
    "SP 800-90C",
    "FCRNG",
    "JEPROC",
    "CCN-STIC-221",
    "CCN-MEGA-EV",
]

CLASS_DEFINITION_SECTIONS = {
    "CCN-PTRNG": "2.2 CCN-PTRNG DEFINITION",
    "CCN-HPTRNG": "3.2 CCN-HPTRNG DEFINITION",
    "CCN-NPTRNG": "4.2 CCN-NPTRNG DEFINITION",
    "CCN-DRNG": "5.2 CCN-DRNG DEFINITION",
    "CCN-EDRNG": "6.2 CCN-EDRNG DEFINITION",
}

CLASS_LABELS = {
    "CCN-PTRNG": "Physical True Random Number Generator",
    "CCN-HPTRNG": "Hybrid Physical True Random Number Generator",
    "CCN-NPTRNG": "Non-Physical True Random Number Generator",
    "CCN-DRNG": "Deterministic Random Number Generator",
    "CCN-EDRNG": "Enhanced Deterministic Random Number Generator",
}

MAJOR_SECTION_TO_CLASS = {
    "2": "CCN-PTRNG",
    "3": "CCN-HPTRNG",
    "4": "CCN-NPTRNG",
    "5": "CCN-DRNG",
    "6": "CCN-EDRNG",
}


SP_REQUIRED_CONCEPTS = [
    ("Entropy Source", "component"),
    ("Noise Source", "component"),
    ("Conditioning Component", "component"),
    ("Health Tests", "component"),
    ("Start-up testing", "concept"),
    ("Continuous test", "concept"),
    ("On-demand test", "concept"),
    ("GetEntropy", "concept"),
    ("GetNoise", "concept"),
    ("HealthTest", "concept"),
    ("IID track", "concept"),
    ("Non-IID track", "concept"),
    ("Restart Tests", "procedure"),
    ("Vetted Conditioning Component", "concept"),
    ("Non-vetted Conditioning Component", "concept"),
    ("Narrowest internal width", "concept"),
    ("Output_Entropy", "function"),
    ("Min-entropy", "concept"),
    ("Raw data", "concept"),
    ("Repetition Count Test", "concept"),
    ("Adaptive Proportion Test", "concept"),
    ("Validation Process", "procedure"),
    ("Data Collection", "procedure"),
]


SP_COMPONENT_TITLES = {
    "Entropy Source",
    "Noise Source",
    "Conditioning Component",
    "Health Tests",
}


SP_MODEL_TITLES = {
    "Stochastic model",
}


SP_FUNCTION_TITLES = {
    "Output_Entropy",
}


SP_PROCEDURE_TITLES = {
    "Restart Tests",
    "Validation Process",
    "Data Collection",
}


SP_PROPERTY_TITLES = {
    "Entropy rate",
}


SP_NAMED_SECTIONS = [
    "Acronyms",
    "Glossary",
    "References",
    "The Narrowest Internal Width",
    "CBC-MAC Specification",
]


SP_FIGURES = [
    (1, "Entropy Source Model"),
    (2, "Entropy Estimation Strategy"),
    (3, "Entropy of the Conditioning Component"),
    (4, "Generic Structure for Permutation Testing"),
    (5, "Pseudo-code of the Fisher-Yates Shuffle"),
]


SP_TABLES = [
    (1, "The narrowest internal width and output lengths of the vetted conditioning functions."),
    (2, "Example cutoff values of the Adaptive Proportion Test"),
    (3, "Plocal values for different r values when L=1 000 000."),
]


SP90A_REQUIRED_CONCEPTS = [
    ("DRBG", "concept"),
    ("DRBG Mechanism", "mechanism"),
    ("DRBG Mechanism Boundary", "boundary"),
    ("Distributed DRBG Mechanism Sub-Boundary", "boundary"),
    ("Entropy Input", "input"),
    ("Randomness Source", "component"),
    ("Entropy Source", "component"),
    ("Approved Entropy Source", "component"),
    ("Live Entropy Source", "component"),
    ("Nonce", "input"),
    ("Personalization String", "input"),
    ("Additional Input", "input"),
    ("Fresh Entropy", "concept"),
    ("Seed", "concept"),
    ("Seed Material", "concept"),
    ("Seed Period", "concept"),
    ("Seedlife", "concept"),
    ("Internal State", "state_component"),
    ("Working State", "state_component"),
    ("Security Strength", "security_property"),
    ("Prediction Resistance", "security_property"),
    ("Backtracking Resistance", "security_property"),
    ("Secure Channel", "concept"),
    ("Instantiate Function", "function"),
    ("Reseed Function", "function"),
    ("Generate Function", "function"),
    ("Uninstantiate Function", "function"),
    ("Health Test Function", "function"),
    ("Hash_DRBG", "mechanism"),
    ("HMAC_DRBG", "mechanism"),
    ("CTR_DRBG", "mechanism"),
    ("Hash_df", "function"),
    ("Block_Cipher_df", "function"),
    ("BCC", "function"),
    ("Block_Encrypt", "function"),
    ("HMAC_DRBG_Update", "function"),
    ("CTR_DRBG_Update", "function"),
    ("Implementation Validation Testing", "procedure"),
    ("Minimal Documentation Requirements", "procedure"),
    ("Health Testing", "procedure"),
    ("Known Answer Testing", "procedure"),
    ("Instantiate Testing", "procedure"),
    ("Generate Testing", "procedure"),
    ("Reseed Testing", "procedure"),
    ("Uninstantiate Testing", "procedure"),
    ("Error Handling", "procedure"),
    ("Catastrophic Error", "concept"),
    ("Error State", "concept"),
]


SP90A_COMPONENT_TITLES = {
    "Randomness Source",
    "Entropy Source",
    "Approved Entropy Source",
    "Live Entropy Source",
}


SP90A_INPUT_TITLES = {
    "Entropy Input",
    "Nonce",
    "Personalization String",
    "Additional Input",
}


SP90A_MECHANISM_TITLES = {
    "DRBG Mechanism",
    "Hash_DRBG",
    "HMAC_DRBG",
    "CTR_DRBG",
}


SP90A_STATE_COMPONENT_TITLES = {
    "Internal State",
    "Working State",
}


SP90A_BOUNDARY_TITLES = {
    "DRBG Mechanism Boundary",
    "Distributed DRBG Mechanism Sub-Boundary",
}


SP90A_SECURITY_PROPERTY_TITLES = {
    "Security Strength",
    "Prediction Resistance",
    "Backtracking Resistance",
}


SP90A_FUNCTION_TITLES = {
    "Instantiate Function",
    "Reseed Function",
    "Generate Function",
    "Uninstantiate Function",
    "Health Test Function",
    "Hash_df",
    "Block_Cipher_df",
    "BCC",
    "Block_Encrypt",
    "HMAC_DRBG_Update",
    "CTR_DRBG_Update",
}


SP90A_PROCEDURE_TITLES = {
    "Implementation Validation Testing",
    "Minimal Documentation Requirements",
    "Health Testing",
    "Known Answer Testing",
    "Instantiate Testing",
    "Generate Testing",
    "Reseed Testing",
    "Uninstantiate Testing",
    "Error Handling",
}


SP90A_FIGURES = [
    (1, "DRBG Functional Model"),
    (2, "DRBG Instantiation"),
    (3, "DRBG Mechanism Functions within a Single Device"),
    (4, "Distributed DRBG Mechanism Functions"),
    (5, "Seed Construction for Instantiation"),
    (6, "Seed Construction for Reseeding"),
    (7, "Sequence of DRBG States"),
    (8, "Hash_DRBG"),
    (9, "HMAC_DRBG Generate Function"),
    (10, "HMAC_DRBG_Update Function"),
    (11, "CTR_DRBG Update Function"),
    (12, "CTR-DRBG"),
]


SP90A_TABLES = [
    (1, "Possible Instantiated Security Strengths"),
    (2, "Definitions for Hash-Based DRBG Mechanisms"),
    (3, "Definitions for the CTR_DRBG"),
]


SP90A_APPENDICES = [
    "Appendix A: (Normative) Conversion and Auxiliary Routines",
    "Appendix B: (Informative) Example Pseudocode for Each DRBG Mechanism",
    "Appendix C: (Informative) DRBG Mechanism Selection",
    "Appendix D: (Informative) References",
    "Appendix E: (Informative) Revisions",
]


SP90A_SECTION_NUMBER_TITLES = {
    "4": "4 Terms and Definitions",
    "5": "5 Symbols and Abbreviated Terms",
    "6": "6 Document Organization",
    "7": "7 Functional Model of a DRBG",
    "7.1": "7.1 Entropy Input",
    "7.2": "7.2 Other Inputs",
    "7.3": "7.3 The Internal State",
    "7.4": "7.4 The DRBG Mechanism Functions",
    "8": "8 DRBG Mechanism Concepts and General Requirements",
    "8.1": "8.1 DRBG Mechanism Functions",
    "8.2": "8.2 DRBG Instantiations",
    "8.3": "8.3 Internal States",
    "8.4": "8.4 Security Strengths Supported by an Instantiation",
    "8.5": "8.5 DRBG Mechanism Boundaries",
    "8.6": "8.6 Seeds",
    "8.6.1": "8.6.1 Seed Construction for Instantiation",
    "8.6.2": "8.6.2 Seed Construction for Reseeding",
    "8.6.3": "8.6.3 Entropy Requirements for the Entropy Input",
    "8.6.4": "8.6.4 Seed Length",
    "8.6.5": "8.6.5 Randomness Source",
    "8.6.6": "8.6.6 Entropy Input and Seed Privacy",
    "8.6.7": "8.6.7 Nonce",
    "8.6.8": "8.6.8 Reseeding",
    "8.6.9": "8.6.9 Seed Use",
    "8.6.10": "8.6.10 Entropy Input and Seed Separation",
    "8.7": "8.7 Other Input to the DRBG Mechanism",
    "8.7.1": "8.7.1 Personalization String",
    "8.7.2": "8.7.2 Additional Input",
    "8.8": "8.8 Prediction Resistance and Backtracking Resistance",
    "9": "9 DRBG Mechanism Functions",
    "9.1": "9.1 Instantiating a DRBG",
    "9.2": "9.2 Reseeding a DRBG Instantiation",
    "9.3": "9.3 Generating Pseudorandom Bits Using a DRBG",
    "9.3.1": "9.3.1 The Generate Function",
    "9.3.2": "9.3.2 Reseeding at the End of the Seedlife",
    "9.3.3": "9.3.3 Handling Prediction Resistance Requests",
    "9.4": "9.4 Removing a DRBG Instantiation",
    "10": "10 DRBG Algorithm Specifications",
    "10.1": "10.1 DRBG Mechanisms Based on Hash Functions",
    "10.1.1": "10.1.1 Hash_DRBG",
    "10.1.1.1": "10.1.1.1 Hash_DRBG Internal State",
    "10.1.1.2": "10.1.1.2 Instantiation of Hash_DRBG",
    "10.1.1.3": "10.1.1.3 Reseeding a Hash_DRBG Instantiation",
    "10.1.1.4": "10.1.1.4 Generating Pseudorandom Bits Using Hash_DRBG",
    "10.1.2": "10.1.2 HMAC_DRBG",
    "10.1.2.1": "10.1.2.1 HMAC_DRBG Internal State",
    "10.1.2.2": "10.1.2.2 The HMAC_DRBG Update Function (Update)",
    "10.1.2.3": "10.1.2.3 Instantiation of HMAC_DRBG",
    "10.1.2.4": "10.1.2.4 Reseeding an HMAC_DRBG Instantiation",
    "10.1.2.5": "10.1.2.5 Generating Pseudorandom Bits Using HMAC_DRBG",
    "10.2": "10.2 DRBG Mechanism Based on Block Ciphers",
    "10.2.1": "10.2.1 CTR_DRBG",
    "10.2.1.1": "10.2.1.1 CTR_DRBG Internal State",
    "10.2.1.2": "10.2.1.2 The Update Function (CTR_DRBG_Update)",
    "10.2.1.3": "10.2.1.3 Instantiation of CTR_DRBG",
    "10.2.1.4": "10.2.1.4 Reseeding a CTR_DRBG Instantiation",
    "10.2.1.5": "10.2.1.5 Generating Pseudorandom Bits Using CTR_DRBG",
    "10.3": "10.3 Auxiliary Functions",
    "10.3.1": "10.3.1 Derivation Function Using a Hash Function (Hash_df)",
    "10.3.2": "10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)",
    "10.3.3": "10.3.3 BCC and Block_Encrypt",
    "11": "11 Assurance",
    "11.1": "11.1 Minimal Documentation Requirements",
    "11.2": "11.2 Implementation Validation Testing",
    "11.3": "11.3 Health Testing",
    "11.3.1": "11.3.1 Known Answer Testing",
    "11.3.2": "11.3.2 Testing the Instantiate Function",
    "11.3.3": "11.3.3 Testing the Generate Function",
    "11.3.4": "11.3.4 Testing the Reseed Function",
    "11.3.5": "11.3.5 Testing the Uninstantiate Function",
    "11.4": "11.4 Error Handling",
    "11.4.1": "11.4.1 Errors Encountered During Normal Operation",
    "11.4.2": "11.4.2 Errors Encountered During Health Testing",
}


def slugify(text: str, sep: str = "-") -> str:
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    normalized = normalized.replace("/", f"{sep}")
    normalized = re.sub(r"[^A-Za-z0-9]+", sep, normalized).strip(sep)
    return re.sub(rf"{re.escape(sep)}+", sep, normalized).lower() or "item"


def source_tag(source_document: str) -> str:
    if source_document == "MEGA":
        return "mega"
    if source_document == "SP 800-90B":
        return "sp80090b"
    if source_document == "SP 800-90A Rev. 1":
        return "90A"
    return slugify(source_document)


def load_document_manifest(root: Path) -> dict[str, dict]:
    manifest_path = root / "data" / "extracted_text" / "documents.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        return {doc["key"]: doc for doc in manifest.get("documents", [])}

    legacy_pages_path = root / "data" / "extracted_text" / "pages.json"
    if not legacy_pages_path.exists():
        raise FileNotFoundError("Run scripts/extract_pdf.py first")
    legacy_pages = json.loads(legacy_pages_path.read_text(encoding="utf-8"))
    return {
        "mega": {
            "key": "mega",
            "source_document": "MEGA",
            "source_file": "mega.pdf",
            "page_count": legacy_pages["page_count"],
            "pages_path": str(legacy_pages_path.relative_to(root)),
            "layout_text": "data/extracted_text/full_text.txt",
            "plain_text": "data/extracted_text/full_text.txt",
        }
    }


def load_layout_pages(root: Path, doc_meta: dict) -> tuple[dict, list[dict]]:
    pages_index_path = root / doc_meta["pages_path"]
    pages_index = json.loads(pages_index_path.read_text(encoding="utf-8"))
    pages = []
    for page_meta in pages_index["pages"]:
        page_path = root / page_meta["path"]
        raw_text = page_path.read_text(encoding="utf-8")
        pages.append(
            {
                "page": page_meta["page"],
                "raw_text": raw_text,
                "clean_text": clean_page(raw_text),
            }
        )
    return pages_index, pages


def clean_page(page_text: str) -> str:
    cleaned = []
    for raw_line in page_text.splitlines():
        line = raw_line.rstrip()
        stripped = line.strip()
        if not stripped:
            cleaned.append("")
            continue
        if "CCN-STIC-2110" in stripped:
            continue
        if "Random Generators Evaluation Methodology v1.0 (MEGA)" in stripped:
            continue
        if stripped.startswith("Centro Criptológico Nacional"):
            continue
        if stripped.startswith("NIST SP 800-90B"):
            continue
        if stripped.startswith("NIST SP 800-90A Rev. 1"):
            continue
        if stripped == "RECOMMENDATION FOR THE ENTROPY SOURCES":
            continue
        if stripped == "USED FOR RANDOM BIT GENERATION":
            continue
        if stripped == "Recommendation for Random Number":
            continue
        if stripped == "Generation Using Deterministic RBGs":
            continue
        if stripped.startswith("This publication is available free of charge from:"):
            continue
        if re.fullmatch(r"\d+", stripped):
            continue
        cleaned.append(line)
    while cleaned and not cleaned[0].strip():
        cleaned.pop(0)
    while cleaned and not cleaned[-1].strip():
        cleaned.pop()
    return "\n".join(cleaned)


def normalize_whitespace(text: str) -> str:
    text = text.replace("\uf0a7", "- ").replace("", "- ").replace("•", "- ")
    lines = [re.sub(r"\s+", " ", line).strip() for line in text.splitlines()]
    paragraphs = []
    current = []
    for line in lines:
        if not line:
            if current:
                paragraphs.append(" ".join(current).strip())
                current = []
            continue
        current.append(line)
    if current:
        paragraphs.append(" ".join(current).strip())
    return "\n\n".join(paragraphs).strip()


def strip_spacing(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def normalize_search_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def build_line_records(pages: list[dict]) -> list[dict]:
    records = []
    for page in pages:
        for line in page["clean_text"].splitlines():
            records.append({"page": page["page"], "text": line})
    return records


def is_probable_section_heading(number: str, title: str) -> bool:
    title = title.strip()
    if not title:
        return False
    ascii_title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    if len(re.findall(r"[A-Za-z]", ascii_title)) < 2:
        return False
    if len(title) > 140:
        return False
    if "...." in title:
        return False
    if "[" in title or "]" in title:
        return False
    if title.endswith("."):
        return False
    if title.startswith(("This ", "The ")):
        return False
    if not (title[0].isalpha() or title[0] == "("):
        return False
    if title[0].islower():
        return False
    if "." not in number:
        alpha_words = re.findall(r"[A-Za-z][A-Za-z-]*", ascii_title)
        has_descriptive_word = any(len(word) >= 3 for word in alpha_words)
        return number in {"1", "2", "3", "4", "5", "6", "7", "8"} and (title.startswith("ANNEX ") or (title.upper() == title and has_descriptive_word) or (title.istitle() and has_descriptive_word))
    return True


def is_glossary_title_candidate(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    if stripped.startswith("[") or re.match(r"^\d", stripped):
        return False
    if is_heading(stripped):
        return False
    if len(stripped) > 100:
        return False
    if len(stripped.split()) > 10:
        return False
    if stripped.endswith((".", ";", ":")):
        return False
    first = stripped[0]
    if not (first.isupper() or first == "("):
        return False
    return True


def is_heading(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    match = re.match(r"^(\d+(?:\.\d+)*)\s+(.+)$", stripped)
    if not match:
        return False
    return is_probable_section_heading(match.group(1), match.group(2).strip())


def collect_sections(records: list[dict], min_page: int = 8) -> list[dict]:
    sections = []
    for idx, record in enumerate(records):
        page = record["page"]
        if page < min_page:
            continue
        line = record["text"].strip()
        match = re.match(r"^(\d+(?:\.\d+)*)\s+(.+)$", line)
        if not match:
            continue
        number = match.group(1)
        title = match.group(2).strip()
        if not is_probable_section_heading(number, title):
            continue
        level = number.count(".") + 1
        sections.append(
            {
                "number": number,
                "title": title,
                "full_title": f"{number} {title}",
                "type": "annex" if title.startswith("ANNEX ") else "section",
                "level": level,
                "start_index": idx,
                "page_start": page,
            }
        )
    deduped = []
    seen = set()
    for section in sections:
        key = (section["number"], section["title"])
        if key in seen:
            continue
        seen.add(key)
        deduped.append(section)
    for i, section in enumerate(deduped):
        end_index = len(records) - 1
        for next_section in deduped[i + 1 :]:
            if next_section["level"] <= section["level"]:
                end_index = next_section["start_index"] - 1
                break
        section["end_index"] = end_index
        section["page_end"] = records[end_index]["page"]
    return deduped


def collect_named_sections(records: list[dict], titles: list[str], min_page: int = 1) -> list[dict]:
    items = []
    for idx, record in enumerate(records):
        if record["page"] < min_page:
            continue
        stripped = record["text"].strip()
        if stripped not in titles:
            continue
        items.append(
            {
                "number": "",
                "title": stripped,
                "full_title": stripped,
                "type": "section",
                "level": 1,
                "start_index": idx,
                "page_start": record["page"],
            }
        )

    deduped = []
    seen = set()
    for section in items:
        if section["title"] in seen:
            continue
        seen.add(section["title"])
        deduped.append(section)

    for i, section in enumerate(deduped):
        end_index = len(records) - 1
        for next_section in deduped[i + 1 :]:
            end_index = next_section["start_index"] - 1
            break
        section["end_index"] = end_index
        section["page_end"] = records[end_index]["page"]
    return deduped


def section_for_index(index: int, sections: list[dict]) -> list[str]:
    matches = []
    for section in sections:
        if section["start_index"] <= index <= section["end_index"]:
            matches.append(section["full_title"])
    return matches


def block_from_indices(records: list[dict], start: int, end: int) -> dict:
    block_records = records[start : end + 1]
    text = "\n".join(record["text"] for record in block_records).strip()
    pages = sorted({record["page"] for record in block_records}) or [None]
    return {
        "text": normalize_whitespace(text),
        "raw_text": text,
        "page_start": pages[0],
        "page_end": pages[-1],
        "pages": pages,
    }


def find_section_by_title(sections: list[dict], full_title: str) -> dict | None:
    for section in sections:
        if section["full_title"] == full_title:
            return section
    return None


def find_first_phrase_page(pages: list[dict], phrase: str) -> tuple[int | None, str]:
    lowered = normalize_search_text(phrase)
    search_pages = [page for page in pages if page["page"] > 7] + [page for page in pages if page["page"] <= 7]
    for page in search_pages:
        clean = page["clean_text"]
        normalized_clean = normalize_search_text(clean)
        if lowered in normalized_clean:
            for paragraph in normalize_whitespace(clean).split("\n\n"):
                if lowered in normalize_search_text(paragraph):
                    return page["page"], paragraph
            return page["page"], normalize_whitespace(clean)[:800]
    return None, ""


def collect_glossary(sections: list[dict], records: list[dict]) -> list[dict]:
    glossary_section = find_section_by_title(sections, "1.4 GLOSSARY")
    next_major = find_section_by_title(sections, "2 PHYSICAL TRUE RANDOM NUMBER GENERATORS")
    if not glossary_section or not next_major:
        return []
    start = glossary_section["start_index"] + 1
    end = next_major["start_index"] - 1
    items = []
    i = start
    while i <= end:
        line = records[i]["text"].strip()
        next_line = records[i + 1]["text"].strip() if i + 1 <= end else ""
        if is_glossary_title_candidate(line) and re.match(r"^\d+\.", next_line):
            title = line
            j = i + 1
            while j <= end:
                current = records[j]["text"].strip()
                following = records[j + 1]["text"].strip() if j + 1 <= end else ""
                if is_glossary_title_candidate(current) and re.match(r"^\d+\.", following):
                    break
                j += 1
            block = block_from_indices(records, i + 1, j - 1)
            items.append(
                {
                    "title": title,
                    "text": block["text"],
                    "page_start": records[i]["page"],
                    "page_end": records[j - 1]["page"],
                    "start_index": i,
                    "end_index": j - 1,
                }
            )
            i = j
            continue
        i += 1
    return items


def collect_inputs(records: list[dict]) -> list[dict]:
    items = []
    pattern = re.compile(r"^\s*(I_[A-Z0-9_]+):\s+(.+)$")
    indices = [i for i, record in enumerate(records) if pattern.match(record["text"].strip())]
    for pos, start in enumerate(indices):
        match = pattern.match(records[start]["text"].strip())
        end = len(records) - 1
        for candidate in indices[pos + 1 :]:
            if candidate > start:
                end = candidate - 1
                break
        for j in range(start + 1, end + 1):
            line = records[j]["text"].strip()
            if is_heading(line):
                end = j - 1
                break
        block = block_from_indices(records, start, end)
        items.append(
            {
                "identifier": match.group(1),
                "title": match.group(2).strip(),
                "text": block["text"],
                "page_start": block["page_start"],
                "page_end": block["page_end"],
                "start_index": start,
                "end_index": end,
            }
        )
    return items


def collect_tasks(records: list[dict]) -> list[dict]:
    items = []
    seen = set()
    for i in range(len(records) - 2):
        line = records[i]["text"].strip()
        next_line = records[i + 1]["text"].strip()
        next_next = records[i + 2]["text"].strip()
        if line in FUNCTIONALITY_CLASSES and re.fullmatch(r"CCN-(?:PTRNG|HPTRNG|NPTRNG|DRNG|EDRNG)-[A-Z][A-Z0-9-]+", next_line) and next_next == "EVALUATION TASK":
            task_id = next_line
            if task_id in seen:
                continue
            seen.add(task_id)
            j = i + 3
            while j < len(records):
                current = records[j]["text"].strip()
                look1 = records[j + 1]["text"].strip() if j + 1 < len(records) else ""
                look2 = records[j + 2]["text"].strip() if j + 2 < len(records) else ""
                if current in FUNCTIONALITY_CLASSES and re.fullmatch(r"CCN-(?:PTRNG|HPTRNG|NPTRNG|DRNG|EDRNG)-[A-Z][A-Z0-9-]+", look1) and look2 == "EVALUATION TASK":
                    break
                if re.match(r"^\d+\.\s", current):
                    break
                j += 1
            block = block_from_indices(records, i, j - 1)
            items.append(
                {
                    "identifier": task_id,
                    "owner_class": line,
                    "text": block["text"],
                    "page_start": block["page_start"],
                    "page_end": block["page_end"],
                    "start_index": i,
                    "end_index": j - 1,
                }
            )
    return items


def collect_tests(records: list[dict]) -> list[dict]:
    items = []
    seen = set()
    test_line = re.compile(r"^(CCN-(?:PTRNG|HPTRNG|NPTRNG|DRNG|EDRNG)-[A-Z][A-Z0-9-]+\s*/\s*[A-Za-z0-9. ]+?)\s+Inputs$")
    for i, record in enumerate(records):
        line = record["text"].strip()
        match = test_line.match(line)
        if not match:
            continue
        test_id = re.sub(r"\s*/\s*", "/", re.sub(r"\s+", " ", match.group(1).strip()))
        if test_id in seen:
            continue
        seen.add(test_id)
        j = i + 1
        while j < len(records):
            current = records[j]["text"].strip()
            if test_line.match(current):
                break
            if is_heading(current):
                break
            j += 1
        block = block_from_indices(records, i, j - 1)
        items.append(
            {
                "identifier": test_id,
                "parent_task": test_id.split("/")[0],
                "text": block["text"],
                "inputs": sorted(set(re.findall(r"\bI_[A-Z0-9_]+\b", block["text"]))),
                "page_start": block["page_start"],
                "page_end": block["page_end"],
                "start_index": i,
                "end_index": j - 1,
            }
        )
    return items


def collect_requirements(records: list[dict], tests: list[dict]) -> list[dict]:
    items = []
    seen = set()
    test_starts = {test["start_index"] for test in tests}

    def requirement_id_from_line(line: str) -> str | None:
        stripped = line.strip()
        if not stripped:
            return None
        is_bullet = stripped[0] in {"-", "•", ""}
        is_numbered_requirement = bool(re.match(r"^\d+\.\s+The TOE(?: design)? shall\b", stripped))
        if not is_bullet and not is_numbered_requirement:
            return None
        if not re.search(r"\bshall\b", stripped, re.IGNORECASE):
            return None
        match = re.search(r"\[([A-Z]+(?:RNG)?\.\d+)\]", stripped)
        return match.group(1) if match else None

    for i, record in enumerate(records):
        line = record["text"].strip()
        req_id = requirement_id_from_line(line)
        if not req_id:
            continue
        if req_id in seen:
            continue
        seen.add(req_id)
        j = i + 1
        while j < len(records):
            current = records[j]["text"].strip()
            if j in test_starts:
                break
            if requirement_id_from_line(current) and current != line:
                break
            if is_heading(current) and j > i + 1:
                break
            j += 1
        block = block_from_indices(records, i, j - 1)
        notes = sorted(set(int(number) for number in re.findall(r"Note\s+(\d+)\s+\[", block["raw_text"])))
        items.append(
            {
                "identifier": req_id,
                "text": block["text"],
                "page_start": block["page_start"],
                "page_end": block["page_end"],
                "start_index": i,
                "end_index": j - 1,
                "note_numbers": notes,
            }
        )
    return items


def collect_notes(records: list[dict]) -> list[dict]:
    items = []
    seen = set()
    pattern = re.compile(r"^Note\s+(\d+)\s+\[([^\]]+)\]$")
    for i, record in enumerate(records):
        line = record["text"].strip()
        match = pattern.match(line)
        if not match:
            continue
        note_number = int(match.group(1))
        title = match.group(2).strip()
        if note_number in seen:
            continue
        seen.add(note_number)
        j = i + 1
        while j < len(records):
            current = records[j]["text"].strip()
            next_match = pattern.match(current)
            if next_match and int(next_match.group(1)) != note_number:
                break
            if re.fullmatch(r"CCN-(?:PTRNG|HPTRNG|NPTRNG|DRNG|EDRNG)-[A-Z][A-Z0-9-]*/[A-Za-z0-9.]+\s+Inputs", current):
                break
            if is_heading(current) and j > i + 1:
                break
            j += 1
        block = block_from_indices(records, i, j - 1)
        items.append(
            {
                "identifier": f"Note {note_number}",
                "note_number": note_number,
                "title": title,
                "text": block["text"],
                "page_start": block["page_start"],
                "page_end": block["page_end"],
                "start_index": i,
                "end_index": j - 1,
            }
        )
    return items


def collect_captions(records: list[dict], label: str, min_page: int = 8, dot_optional: bool = False) -> list[dict]:
    items = []
    seen = set()
    if dot_optional:
        pattern = re.compile(rf"^{label}\s+(\d+)(?:\.\s+|\s+)(.+)$")
    else:
        pattern = re.compile(rf"^{label}\s+(\d+)\.\s+(.+)$")
    for i, record in enumerate(records):
        page = record["page"]
        if page < min_page:
            continue
        line = strip_spacing(record["text"])
        match = pattern.match(line)
        if not match:
            continue
        title = match.group(2).strip()
        if "...." in title or title.endswith(".."):
            continue
        number = int(match.group(1))
        key = (number, title)
        if key in seen:
            continue
        seen.add(key)
        items.append(
            {
                "identifier": f"{label} {number}",
                "number": number,
                "title": title,
                "page_start": page,
                "page_end": page,
                "start_index": i,
                "end_index": i,
                "text": line,
            }
        )
    return items


def collect_reference_entries(records: list[dict]) -> list[dict]:
    items = []
    start = None
    for i, record in enumerate(records):
        if record["text"].strip() == "8 REFERENCES":
            start = i + 1
            break
    if start is None:
        return items
    i = start
    pattern = re.compile(r"^\[([^\]]+)\]\s+(.+)$")
    while i < len(records):
        line = records[i]["text"].strip()
        match = pattern.match(line)
        if not match:
            i += 1
            continue
        token = match.group(1).strip()
        parts = [match.group(2).strip()]
        j = i + 1
        while j < len(records):
            current = records[j]["text"].strip()
            if not current:
                j += 1
                continue
            if pattern.match(current) or is_heading(current):
                break
            parts.append(current)
            j += 1
        items.append(
            {
                "token": token,
                "description": strip_spacing(" ".join(parts)),
                "page_start": records[i]["page"],
                "page_end": records[j - 1]["page"],
                "start_index": i,
                "end_index": j - 1,
            }
        )
        i = j
    return items


def classify_term(title: str, text: str = "") -> tuple[str, str, list[str]]:
    aliases: list[str] = []
    canonical = title
    if title in PARAMETER_SET_TITLES:
        canonical, aliases = PARAMETER_SET_TITLES[title]
        return "parameter_set", canonical, aliases
    if title.startswith("Set "):
        normalized_text = normalize_search_text(text)
        if "real-world scenarios" in normalized_text:
            return "parameter_set", "A_real", [title, "Set A_real"]
        if "not sufficient" in normalized_text or "its complement" in normalized_text:
            return "parameter_set", "A_bad", [title, "Set A_bad"]
        if "sufficient" in normalized_text or "greater or equal to 0.98" in normalized_text or "greater than or equal to 0.98" in normalized_text:
            return "parameter_set", "A_good", [title, "Set A_good"]
    canonical = re.sub(r",\s*[^\s]+$", "", canonical).strip()
    if canonical in MODEL_TITLES:
        return "model", canonical, aliases
    if canonical in PROCEDURE_TITLES:
        return "procedure", canonical, aliases
    if canonical in PROPERTY_TITLES:
        return "property", canonical, aliases
    if canonical in FUNCTION_TITLES:
        return "function", canonical, aliases
    if canonical in COMPONENT_TITLES:
        return "component", canonical, aliases
    return "concept", canonical, aliases


def clean_plain_lines(text: str) -> list[str]:
    lines = []
    for raw_line in text.splitlines():
        stripped = raw_line.strip()
        if not stripped:
            lines.append("")
            continue
        if stripped.startswith("This publication is available free of charge from:"):
            continue
        if stripped.startswith("NIST SP 800-90B"):
            continue
        if stripped == "RECOMMENDATION FOR THE ENTROPY SOURCES":
            continue
        if stripped == "USED FOR RANDOM BIT GENERATION":
            continue
        if re.fullmatch(r"\d+", stripped):
            continue
        lines.append(stripped)
    return lines


def collect_sp_glossary_plain(plain_text: str) -> list[dict]:
    lines = clean_plain_lines(plain_text)
    try:
        start = lines.index("Glossary") + 1
    except ValueError:
        return []
    try:
        end = lines.index("References", start)
    except ValueError:
        end = len(lines)
    lines = lines[start:end]

    items = []
    i = 0
    while i < len(lines):
        while i < len(lines) and not lines[i]:
            i += 1
        if i >= len(lines):
            break

        term_lines = []
        while i < len(lines) and lines[i]:
            term_lines.append(lines[i])
            i += 1

        while i < len(lines) and not lines[i]:
            i += 1

        definition_lines = []
        while i < len(lines):
            if not lines[i]:
                j = i
                while j < len(lines) and not lines[j]:
                    j += 1
                if j >= len(lines):
                    i = j
                    break
                next_line = lines[j]
                next_next = lines[j + 1] if j + 1 < len(lines) else ""
                if next_line and (not next_next or next_next[0].isupper() or next_next.startswith("(")):
                    i = j
                    break
                i = j
                continue
            definition_lines.append(lines[i])
            i += 1

        title = " ".join(term_lines).strip()
        text = " ".join(definition_lines).strip()
        if title and text and len(title) <= 120:
            items.append({"title": title, "text": text})
    return items


def classify_sp_term(title: str) -> str:
    if title in SP_COMPONENT_TITLES:
        return "component"
    if title in SP_MODEL_TITLES:
        return "model"
    if title in SP_FUNCTION_TITLES:
        return "function"
    if title in SP_PROCEDURE_TITLES:
        return "procedure"
    if title in SP_PROPERTY_TITLES:
        return "property"
    return "concept"


def normalize_sp90a_term_title(title: str) -> tuple[str, list[str]]:
    canonical_map = {
        "Deterministic Random Bit Generator (DRBG)": "DRBG",
        "Implementation Testing for Validation": "Implementation Validation Testing",
        "Source of Randomness": "Randomness Source",
    }
    canonical = canonical_map.get(title, title)
    aliases = [title] if canonical != title else []
    return canonical, aliases


def classify_sp90a_term(title: str) -> str:
    if title in SP90A_COMPONENT_TITLES:
        return "component"
    if title in SP90A_INPUT_TITLES:
        return "input"
    if title in SP90A_MECHANISM_TITLES:
        return "mechanism"
    if title in SP90A_STATE_COMPONENT_TITLES:
        return "state_component"
    if title in SP90A_BOUNDARY_TITLES:
        return "boundary"
    if title in SP90A_SECURITY_PROPERTY_TITLES:
        return "security_property"
    if title in SP90A_FUNCTION_TITLES:
        return "function"
    if title in SP90A_PROCEDURE_TITLES:
        return "procedure"
    return "concept"


def collect_sp90a_terms(records: list[dict], sections: list[dict]) -> list[dict]:
    start_section = find_section_by_title(sections, "4 Terms and Definitions")
    end_section = find_section_by_title(sections, "5 Symbols and Abbreviated Terms")
    if not start_section or not end_section:
        return []

    entries = []
    current_term_parts: list[str] = []
    current_definition_lines: list[str] = []
    current_start_index: int | None = None
    split_col = 26

    def flush(current_end_index: int) -> None:
        nonlocal current_term_parts, current_definition_lines, current_start_index
        if not current_term_parts or current_start_index is None:
            current_term_parts = []
            current_definition_lines = []
            current_start_index = None
            return
        title = " ".join(part.strip() for part in current_term_parts if part.strip()).strip()
        text = normalize_whitespace("\n".join(current_definition_lines))
        if title and text:
            canonical_title, aliases = normalize_sp90a_term_title(title)
            entries.append(
                {
                    "title": canonical_title,
                    "aliases": aliases,
                    "text": text,
                    "page_start": records[current_start_index]["page"],
                    "page_end": records[current_end_index]["page"],
                    "start_index": current_start_index,
                    "end_index": current_end_index,
                }
            )
        current_term_parts = []
        current_definition_lines = []
        current_start_index = None

    for idx in range(start_section["start_index"] + 1, end_section["start_index"]):
        line = records[idx]["text"].rstrip()
        stripped = line.strip()
        if not stripped:
            continue

        left = line[:split_col].strip()
        right = line[split_col:].strip() if len(line) > split_col else ""
        is_term_fragment = bool(left and not re.match(r"^\d+\.\s", left))

        if left and right:
            continuation = False
            if current_term_parts:
                if right[0].islower() or right[0] in {")", ",", ";"}:
                    continuation = True
                elif left in {"Boundary", "Generator", "for Validation"}:
                    continuation = True
            if continuation:
                current_term_parts.append(left)
                current_definition_lines.append(right)
                continue
            flush(idx - 1 if idx > start_section["start_index"] + 1 else idx)
            current_term_parts = [left]
            current_definition_lines = [right]
            current_start_index = idx
            continue

        if right:
            if not current_term_parts:
                continue
            current_definition_lines.append(right)
            continue

        if is_term_fragment:
            if current_term_parts:
                current_term_parts.append(left)
            else:
                current_term_parts = [left]
                current_start_index = idx
            continue

        if current_term_parts:
            current_definition_lines.append(stripped)

    flush(end_section["start_index"] - 1)
    return entries


def edge_key(source: str, rel: str, target: str) -> tuple[str, str, str]:
    return (source, rel, target)


def add_edge(edges: list[dict], edge_seen: set[tuple[str, str, str]], source: str, rel: str, target: str, **kwargs) -> None:
    if not source or not target:
        return
    key = edge_key(source, rel, target)
    if source == target or key in edge_seen:
        return
    edge_seen.add(key)
    edge = {
        "id": f"edge-{len(edges) + 1:05d}",
        "source": source,
        "target": target,
        "type": rel,
        "explicit": kwargs.get("explicit", True),
        "inference_level": kwargs.get("inference_level", "none" if kwargs.get("explicit", True) else "low"),
        "page_start": kwargs.get("page_start"),
        "page_end": kwargs.get("page_end"),
        "section_refs": kwargs.get("section_refs", []),
        "evidence_ids": kwargs.get("evidence_ids", []),
        "notes": kwargs.get("notes", ""),
    }
    edges.append(edge)


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: json.dumps(value, ensure_ascii=False) if isinstance(value, (list, dict)) else value for key, value in row.items() if key in fieldnames})


def infer_owner_class_from_sections(section_refs: list[str]) -> str | None:
    for section_ref in section_refs:
        match = re.match(r"^(\d+)", section_ref)
        if match and match.group(1) in MAJOR_SECTION_TO_CLASS:
            return MAJOR_SECTION_TO_CLASS[match.group(1)]
    return None


def compact_identifier(identifier: str) -> str:
    head, slash, tail = identifier.partition("/")
    if not slash:
        return identifier
    return f"{head}/{tail.replace(' ', '')}"


def deepest_section(section_refs: list[str]) -> str | None:
    return section_refs[-1] if section_refs else None


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    manifest = load_document_manifest(root)
    if "mega" not in manifest:
        raise FileNotFoundError("Missing MEGA extraction; run scripts/extract_pdf.py first")

    existing_nodes_path = root / "graph" / "nodes.json"
    existing_edges_path = root / "graph" / "edges.json"
    baseline_node_count = 0
    baseline_edge_count = 0
    if existing_nodes_path.exists():
        baseline_node_count = len(json.loads(existing_nodes_path.read_text(encoding="utf-8")))
    if existing_edges_path.exists():
        baseline_edge_count = len(json.loads(existing_edges_path.read_text(encoding="utf-8")))

    mega_meta = manifest["mega"]
    pages_index, pages = load_layout_pages(root, mega_meta)
    sp_meta = manifest.get("sp80090b")
    sp90a_meta = manifest.get("sp80090a")
    sp_pages_index = None
    sp_pages: list[dict] = []
    sp_plain_text = ""
    if sp_meta:
        sp_pages_index, sp_pages = load_layout_pages(root, sp_meta)
        sp_plain_text = (root / sp_meta["plain_text"]).read_text(encoding="utf-8")
    sp90a_pages_index = None
    sp90a_pages: list[dict] = []
    sp90a_plain_text = ""
    if sp90a_meta:
        sp90a_pages_index, sp90a_pages = load_layout_pages(root, sp90a_meta)
        sp90a_plain_text = (root / sp90a_meta["plain_text"]).read_text(encoding="utf-8")

    records = build_line_records(pages)
    sections = collect_sections(records)
    glossary = collect_glossary(sections, records)
    inputs = collect_inputs(records)
    tasks = collect_tasks(records)
    tests = collect_tests(records)
    requirements = collect_requirements(records, tests)
    notes = collect_notes(records)
    tables = collect_captions(records, "Table")
    figures = collect_captions(records, "Figure")
    references = collect_reference_entries(records)
    note_title_counts = defaultdict(int)
    for item in notes:
        note_title_counts[item["title"]] += 1

    nodes: dict[str, dict] = {}
    title_index: dict[str, dict[str, str]] = defaultdict(dict)
    alias_index: dict[str, set[str]] = defaultdict(set)
    open_questions: list[str] = []

    def register_alias(alias: str, node_id: str) -> None:
        if alias:
            alias_index[alias.lower()].add(node_id)

    def add_node(node_id: str, title: str, node_type: str, **kwargs) -> dict:
        aliases = sorted(set(kwargs.get("aliases", [])))
        source_document = kwargs.get("source_document", "MEGA")
        source_file = kwargs.get("source_file", "mega.pdf")
        node = {
            "id": node_id,
            "title": title,
            "type": node_type,
            "source_document": source_document,
            "source_file": source_file,
            "page_start": kwargs.get("page_start"),
            "page_end": kwargs.get("page_end"),
            "section_refs": kwargs.get("section_refs", []),
            "requirement_ids": kwargs.get("requirement_ids", []),
            "task_ids": kwargs.get("task_ids", []),
            "test_ids": kwargs.get("test_ids", []),
            "note_ids": kwargs.get("note_ids", []),
            "aliases": aliases,
            "tags": kwargs.get("tags", ["mega", node_type]),
            "status": kwargs.get("status", "grounded"),
            "needs_review": kwargs.get("needs_review", False),
            "explicit_relations_verified": kwargs.get("explicit_relations_verified", True),
            "content": kwargs.get("content", ""),
            "owner_class": kwargs.get("owner_class"),
            "identifier": kwargs.get("identifier"),
            "description": kwargs.get("description", ""),
            "evidence_ids": kwargs.get("evidence_ids", []),
            "extraction_confidence": kwargs.get("extraction_confidence", "high"),
            "referenced_entities": kwargs.get("referenced_entities", []),
        }
        nodes[node_id] = node
        title_index[source_document][title.lower()] = node_id
        register_alias(title, node_id)
        for alias in aliases:
            register_alias(alias, node_id)
        return node

    def lookup(title: str, source_document: str = "MEGA") -> str | None:
        return title_index.get(source_document, {}).get(title.lower())

    def ensure_seeded_entity(title: str, node_type: str) -> str:
        existing = lookup(title)
        if existing:
            return existing
        page, snippet = find_first_phrase_page(pages, title)
        if page is None:
            open_questions.append(f"Could not ground seeded entity '{title}' with a direct phrase search.")
            page = 1
        return add_node(
            f"{node_type}-{slugify(title)}",
            title,
            node_type,
            page_start=page,
            page_end=page,
            section_refs=[],
            aliases=[],
            content=snippet or title,
            needs_review=not bool(snippet),
            explicit_relations_verified=bool(snippet),
        )["id"]

    methodology_section_titles = ["1.1 OBJECTIVE", "1.2 STRUCTURE OF THE DOCUMENT", "1.3 EVALUATION PROCESS"]
    methodology_parts = []
    methodology_pages = []
    for title in methodology_section_titles:
        section = find_section_by_title(sections, title)
        if section:
            block = block_from_indices(records, section["start_index"], section["end_index"])
            methodology_parts.append(block["text"])
            methodology_pages.extend(block["pages"])

    add_node(
        "mega",
        "MEGA",
        "methodology",
        page_start=min(methodology_pages) if methodology_pages else 1,
        page_end=max(methodology_pages) if methodology_pages else 1,
        section_refs=methodology_section_titles,
        content="\n\n".join(methodology_parts),
        aliases=["Random Generators Evaluation Methodology", "CCN-STIC 2110"],
        tags=["mega", "methodology"],
    )
    add_node(
        "document-mega-pdf",
        "mega.pdf",
        "document",
        page_start=1,
        page_end=pages_index["page_count"],
        section_refs=[],
        content="Random Generators Evaluation Methodology (MEGA), CCN-STIC 2110, November 2025.",
        tags=["mega", "document"],
    )

    for section in sections:
        add_node(
            f"section-{slugify(section['full_title'])}",
            section["full_title"],
            section["type"],
            page_start=section["page_start"],
            page_end=section["page_end"],
            section_refs=[section["full_title"]],
            content=block_from_indices(records, section["start_index"], section["end_index"])["text"][:3000],
            tags=["mega", section["type"]],
        )

    section_by_number = {section["number"]: section for section in sections}

    for class_id in FUNCTIONALITY_CLASSES:
        section = find_section_by_title(sections, CLASS_DEFINITION_SECTIONS[class_id])
        block = block_from_indices(records, section["start_index"], section["end_index"]) if section else {"text": "", "page_start": None, "page_end": None}
        add_node(
            f"class-{slugify(class_id)}",
            class_id,
            "functionality_class",
            page_start=block["page_start"],
            page_end=block["page_end"],
            section_refs=[CLASS_DEFINITION_SECTIONS[class_id]] if section else [],
            aliases=[CLASS_LABELS[class_id]],
            content=block["text"],
            tags=["mega", "functionality_class", class_id.lower()],
        )

    for item in glossary:
        node_type, canonical, aliases = classify_term(item["title"], item["text"])
        node_id = lookup(canonical) or f"{node_type}-{slugify(canonical)}"
        if node_id in nodes:
            node = nodes[node_id]
            node["aliases"] = sorted(set(node["aliases"] + aliases + ([item["title"]] if item["title"] != canonical else [])))
            node["content"] = item["text"] if len(item["text"]) > len(node["content"]) else node["content"]
            node["page_start"] = min(filter(None, [node["page_start"], item["page_start"]]))
            node["page_end"] = max(filter(None, [node["page_end"], item["page_end"]]))
            register_alias(item["title"], node_id)
            for alias in node["aliases"]:
                register_alias(alias, node_id)
        else:
            add_node(
                node_id,
                canonical,
                node_type,
                page_start=item["page_start"],
                page_end=item["page_end"],
                section_refs=section_for_index(item["start_index"], sections),
                aliases=aliases + ([item["title"]] if item["title"] != canonical else []),
                content=item["text"],
                tags=["mega", node_type],
            )

    for title, node_type in REQUIRED_SEEDED_ENTITIES:
        ensure_seeded_entity(title, node_type)

    for item in inputs:
        section_refs = section_for_index(item["start_index"], sections)
        owner_class = infer_owner_class_from_sections(section_refs)
        requirement_ids = sorted(set(re.findall(r"\[([A-Z]+(?:RNG)?\.\d+)\]", item["text"])))
        add_node(
            f"input-{slugify(item['identifier'])}",
            item["identifier"],
            "input",
            page_start=item["page_start"],
            page_end=item["page_end"],
            section_refs=section_refs,
            aliases=[item["title"]],
            content=item["text"],
            owner_class=owner_class,
            requirement_ids=requirement_ids,
            tags=["mega", "input"],
        )

    for item in tasks:
        add_node(
            f"task-{slugify(item['identifier'])}",
            item["identifier"],
            "evaluation_task",
            page_start=item["page_start"],
            page_end=item["page_end"],
            section_refs=section_for_index(item["start_index"], sections),
            content=item["text"],
            owner_class=item["owner_class"],
            tags=["mega", "evaluation_task"],
        )

    for item in tests:
        aliases = []
        compact = compact_identifier(item["identifier"])
        if compact != item["identifier"]:
            aliases.append(compact)
        add_node(
            f"test-{slugify(item['identifier'])}",
            item["identifier"],
            "evaluation_test",
            page_start=item["page_start"],
            page_end=item["page_end"],
            section_refs=section_for_index(item["start_index"], sections),
            content=item["text"],
            owner_class=next((class_id for class_id in FUNCTIONALITY_CLASSES if item["parent_task"].startswith(class_id)), None),
            task_ids=[item["parent_task"]],
            aliases=aliases,
            tags=["mega", "evaluation_test"],
        )

    explicit_input_ids = {item["identifier"] for item in inputs}
    referenced_input_ids = sorted({input_id for test in tests for input_id in test["inputs"]})
    for input_id in referenced_input_ids:
        if input_id in explicit_input_ids or lookup(input_id):
            continue
        page, snippet = find_first_phrase_page(pages, input_id)
        add_node(
            f"input-{slugify(input_id)}",
            input_id,
            "input",
            page_start=page,
            page_end=page,
            section_refs=[],
            content=snippet or input_id,
            aliases=[],
            owner_class="CCN-NPTRNG" if input_id == "I_ENT" else None,
            status="uncertain",
            needs_review=True,
            explicit_relations_verified=False,
            extraction_confidence="medium",
            tags=["mega", "input", "uncertain"],
        )
        open_questions.append(
            "Input identifier 'I_ENT' appears inside the NPTRNG internal-entropy test but no explicit input heading was found; it may be a layout-truncated reference to I_ENT_NP."
            if input_id == "I_ENT"
            else f"Input identifier '{input_id}' is referenced by a test but is not defined by an explicit input heading."
        )

    for item in requirements:
        owner_class = f"CCN-{item['identifier'].split('.')[0]}"
        section_refs = section_for_index(item["start_index"], sections)
        requirement_section_ref = section_refs[-1] if section_refs else None
        test_ids = [test["identifier"] for test in tests if requirement_section_ref and requirement_section_ref in section_for_index(test["start_index"], sections)]
        if not test_ids:
            test_ids = [
                test["identifier"]
                for test in tests
                if item["start_index"] <= test["start_index"] <= item["end_index"] + 80
                or (test["parent_task"].startswith(owner_class) and test["page_start"] >= item["page_start"] and test["page_start"] <= item["page_end"] + 2)
            ]
        note_ids = [f"Note {number}" for number in item["note_numbers"]]
        add_node(
            f"req-{slugify(item['identifier'])}",
            item["identifier"],
            "requirement",
            page_start=item["page_start"],
            page_end=item["page_end"],
            section_refs=section_refs,
            content=item["text"],
            owner_class=owner_class,
            test_ids=sorted(set(test_ids)),
            note_ids=note_ids,
            tags=["mega", "requirement"],
        )

    for item in notes:
        aliases = [f"Note {item['note_number']}"]
        if note_title_counts[item["title"]] == 1:
            aliases.insert(0, item["title"])
        add_node(
            f"note-{item['note_number']:02d}",
            f"Note {item['note_number']} [{item['title']}]",
            "note",
            page_start=item["page_start"],
            page_end=item["page_end"],
            section_refs=section_for_index(item["start_index"], sections),
            aliases=aliases,
            content=item["text"],
            tags=["mega", "note"],
        )

    for item in tables:
        add_node(
            f"table-{item['number']:02d}",
            f"Table {item['number']}. {item['title']}",
            "table",
            page_start=item["page_start"],
            page_end=item["page_end"],
            section_refs=section_for_index(item["start_index"], sections),
            content=item["text"],
            tags=["mega", "table"],
        )

    for item in figures:
        title = item["title"].replace("Figure 5.", "CCN-EDRNG Design Scheme").strip()
        add_node(
            f"figure-{item['number']:02d}",
            f"Figure {item['number']}. {title}",
            "figure",
            page_start=item["page_start"],
            page_end=item["page_end"],
            section_refs=section_for_index(item["start_index"], sections),
            content=item["text"],
            tags=["mega", "figure"],
        )

    annex_section = find_section_by_title(sections, "7 ANNEX A: TRACEABILITY OF EVALUATION TASKS")
    if annex_section:
        block = block_from_indices(records, annex_section["start_index"], annex_section["end_index"])
        add_node(
            "annex-a",
            "Annex A: Traceability of Evaluation Tasks",
            "annex",
            page_start=block["page_start"],
            page_end=block["page_end"],
            section_refs=["7 ANNEX A: TRACEABILITY OF EVALUATION TASKS"],
            content=block["text"],
            tags=["mega", "annex"],
        )

    for entry in references:
        title = entry["token"]
        node_type = "standard" if title in REQUIRED_STANDARD_NAMES else "reference"
        add_node(
            f"{node_type}-{slugify(title)}",
            title,
            node_type,
            page_start=entry["page_start"],
            page_end=entry["page_end"],
            section_refs=["8 REFERENCES"],
            aliases=[],
            content=entry["description"],
            tags=["mega", node_type],
        )

    for standard_name in REQUIRED_STANDARD_NAMES:
        if not lookup(standard_name):
            page, snippet = find_first_phrase_page(pages, standard_name)
            add_node(
                f"standard-{slugify(standard_name)}",
                standard_name,
                "standard",
                page_start=page,
                page_end=page,
                section_refs=[],
                content=snippet or standard_name,
                tags=["mega", "standard"],
                needs_review=not bool(snippet),
                explicit_relations_verified=bool(snippet),
            )

    alias_specs = [
        ("alias-a-good", "Set A_good", "A_good"),
        ("alias-a-bad", "Set A_bad", "A_bad"),
        ("alias-a-real", "Set A_real", "A_real"),
        ("alias-health-tests-block", "Health Tests Block", "Health Tests"),
        ("alias-post-processing-block", "Post-Processing Block", "Post-Processing Component"),
    ]
    for alias_id, alias_title, target_title in alias_specs:
        target_id = lookup(target_title)
        if not target_id:
            continue
        page, snippet = find_first_phrase_page(pages, alias_title)
        add_node(
            alias_id,
            alias_title,
            "term_alias",
            page_start=page,
            page_end=page,
            content=snippet or alias_title,
            aliases=[],
            tags=["mega", "term_alias"],
        )

    edrng_section = find_section_by_title(sections, "6.4.1.3.9 DRNG Functions")
    if edrng_section:
        edrng_block = block_from_indices(records, edrng_section["start_index"], edrng_section["end_index"])["text"]
        edrng_variant_page, _ = find_first_phrase_page(pages, "CCN-EDRNG-ALGORITHMIC/DRG.3.9")
        if "CCN-DRNG-ALGORITHMIC/DRG.3.9" in edrng_block and edrng_variant_page:
            open_questions.append(
                "EDRNG DRNG-functions evaluation uses the explicit test identifier 'CCN-DRNG-ALGORITHMIC/DRG.3.9' in section 6.4.1.3.9, while Annex A Table 60 lists 'CCN-EDRNG-ALGORITHMIC/DRG.3.9'."
            )

    glossary_section_id = lookup("1.4 GLOSSARY")
    section_node_ids = {node["title"]: node["id"] for node in nodes.values() if node["type"] in {"section", "annex"}}
    requirement_task_map: dict[str, set[str]] = defaultdict(set)
    for node in nodes.values():
        if node["type"] == "requirement":
            for test_name in node.get("test_ids", []):
                test_node_id = lookup(test_name)
                if test_node_id:
                    for task_name in nodes[test_node_id].get("task_ids", []):
                        requirement_task_map[node["id"]].add(task_name)

    section_task_ids: dict[str, list[str]] = defaultdict(list)
    section_test_ids: dict[str, list[str]] = defaultdict(list)
    section_requirement_ids: dict[str, list[str]] = defaultdict(list)
    section_note_ids: dict[str, list[str]] = defaultdict(list)
    section_table_ids: dict[str, list[str]] = defaultdict(list)
    section_figure_ids: dict[str, list[str]] = defaultdict(list)

    for node in nodes.values():
        section_ref = deepest_section(node.get("section_refs", []))
        if not section_ref:
            continue
        if node["type"] == "evaluation_task":
            section_task_ids[section_ref].append(node["id"])
        elif node["type"] == "evaluation_test":
            section_test_ids[section_ref].append(node["id"])
        elif node["type"] == "requirement":
            section_requirement_ids[section_ref].append(node["id"])
        elif node["type"] == "note":
            section_note_ids[section_ref].append(node["id"])
        elif node["type"] == "table":
            section_table_ids[section_ref].append(node["id"])
        elif node["type"] == "figure":
            section_figure_ids[section_ref].append(node["id"])

    canonical_term_titles = [
        node["title"]
        for node in nodes.values()
        if node["type"] in {"concept", "component", "model", "property", "procedure", "function", "parameter_set"}
    ]
    canonical_term_titles = sorted(canonical_term_titles, key=len, reverse=True)

    edges: list[dict] = []
    edge_seen: set[tuple[str, str, str]] = set()

    mega_id = lookup("MEGA")
    document_id = lookup("mega.pdf")

    add_edge(edges, edge_seen, document_id, "defines", mega_id, page_start=1, page_end=pages_index["page_count"])
    add_edge(edges, edge_seen, mega_id, "described_in", document_id, page_start=1, page_end=pages_index["page_count"])

    for section in sections:
        section_id = lookup(section["full_title"])
        parent_section_id = None
        if "." in section["number"]:
            parts = section["number"].split(".")
            while len(parts) > 1:
                parts = parts[:-1]
                candidate = ".".join(parts)
                if candidate in section_by_number:
                    parent_section_id = lookup(section_by_number[candidate]["full_title"])
                    break
        if parent_section_id:
            add_edge(edges, edge_seen, parent_section_id, "has_section", section_id, page_start=section["page_start"], page_end=section["page_end"])
            add_edge(edges, edge_seen, section_id, "part_of", parent_section_id, explicit=False, inference_level="low", page_start=section["page_start"], page_end=section["page_end"])
        else:
            add_edge(edges, edge_seen, mega_id, "has_section", section_id, page_start=section["page_start"], page_end=section["page_end"])
        add_edge(edges, edge_seen, section_id, "described_in", document_id, page_start=section["page_start"], page_end=section["page_end"])

    for class_id in FUNCTIONALITY_CLASSES:
        class_node_id = lookup(class_id)
        add_edge(edges, edge_seen, mega_id, "has_class", class_node_id)

    for glossary_item in glossary:
        node_id = lookup(classify_term(glossary_item["title"], glossary_item["text"])[1])
        add_edge(edges, edge_seen, mega_id, "has_glossary_term", node_id, page_start=glossary_item["page_start"], page_end=glossary_item["page_end"])
        if glossary_section_id:
            add_edge(edges, edge_seen, glossary_section_id, "has_glossary_term", node_id, page_start=glossary_item["page_start"], page_end=glossary_item["page_end"])
            add_edge(edges, edge_seen, node_id, "part_of", glossary_section_id, explicit=False, inference_level="low", page_start=glossary_item["page_start"], page_end=glossary_item["page_end"])

    for title in REQUIRED_STANDARD_NAMES:
        standard_id = lookup(title)
        if title == "CCN-MEMeC":
            add_edge(edges, edge_seen, mega_id, "supports", standard_id)
        elif title in {"AIS-20", "AIS-31", "SP 800-90A", "SP 800-90B", "SP 800-90C"}:
            add_edge(edges, edge_seen, mega_id, "aligned_with", standard_id)
        else:
            add_edge(edges, edge_seen, mega_id, "references", standard_id)
        for section in sections:
            section_id = lookup(section["full_title"])
            if title.lower() in nodes[section_id]["content"].lower():
                add_edge(edges, edge_seen, section_id, "references", standard_id, explicit=False, inference_level="low", page_start=section["page_start"], page_end=section["page_end"])

    for item in inputs:
        input_id = lookup(item["identifier"])
        if nodes[input_id]["owner_class"] and lookup(nodes[input_id]["owner_class"]):
            add_edge(edges, edge_seen, lookup(nodes[input_id]["owner_class"]), "has_input", input_id, page_start=item["page_start"], page_end=item["page_end"])
        for req_id in nodes[input_id]["requirement_ids"]:
            req_node_id = lookup(req_id)
            if req_node_id:
                add_edge(edges, edge_seen, input_id, "supports", req_node_id, explicit=False, inference_level="low")

    for item in tasks:
        task_id = lookup(item["identifier"])
        class_node_id = lookup(item["owner_class"])
        add_edge(edges, edge_seen, class_node_id, "has_task", task_id, page_start=item["page_start"], page_end=item["page_end"])
        task_section_id = section_node_ids.get(deepest_section(nodes[task_id]["section_refs"]))
        if task_section_id:
            add_edge(edges, edge_seen, task_section_id, "has_task", task_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
            add_edge(edges, edge_seen, task_id, "part_of", task_section_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])

    for item in tests:
        test_id = lookup(item["identifier"])
        parent_task_id = lookup(item["parent_task"])
        add_edge(edges, edge_seen, parent_task_id, "has_test", test_id, page_start=item["page_start"], page_end=item["page_end"])
        parent_task_node = nodes[parent_task_id]
        test_section_id = section_node_ids.get(deepest_section(nodes[test_id]["section_refs"]))
        if test_section_id:
            add_edge(edges, edge_seen, test_section_id, "has_test", test_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
            add_edge(edges, edge_seen, test_id, "part_of", test_section_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
        for input_name in item["inputs"]:
            input_id = lookup(input_name)
            if input_id:
                add_edge(edges, edge_seen, test_id, "requires_input", input_id, page_start=item["page_start"], page_end=item["page_end"])
                if parent_task_node["owner_class"] and lookup(parent_task_node["owner_class"]):
                    add_edge(edges, edge_seen, lookup(parent_task_node["owner_class"]), "has_input", input_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])

    for item in requirements:
        req_id = lookup(item["identifier"])
        class_node_id = lookup(f"CCN-{item['identifier'].split('.')[0]}")
        add_edge(edges, edge_seen, class_node_id, "has_requirement", req_id, page_start=item["page_start"], page_end=item["page_end"])
        req_section_id = section_node_ids.get(deepest_section(nodes[req_id]["section_refs"]))
        if req_section_id:
            add_edge(edges, edge_seen, req_section_id, "has_requirement", req_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
            add_edge(edges, edge_seen, req_id, "part_of", req_section_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
        for test_name in nodes[req_id]["test_ids"]:
            test_node_id = lookup(test_name)
            if test_node_id:
                add_edge(edges, edge_seen, test_node_id, "validates", req_id, explicit=False, inference_level="low")
                add_edge(edges, edge_seen, req_id, "validated_by", test_node_id, explicit=False, inference_level="low")
                for task_name in nodes[test_node_id].get("task_ids", []):
                    task_node_id = lookup(task_name)
                    if task_node_id:
                        add_edge(edges, edge_seen, task_node_id, "has_requirement", req_id, explicit=False, inference_level="low")
                        add_edge(edges, edge_seen, req_id, "part_of", task_node_id, explicit=False, inference_level="low")
                for input_name in re.findall(r"\bI_[A-Z0-9_]+\b", nodes[test_node_id]["content"]):
                    input_node_id = lookup(input_name)
                    if input_node_id:
                        add_edge(edges, edge_seen, req_id, "requires_input", input_node_id, explicit=False, inference_level="low")
        for note_name in nodes[req_id]["note_ids"]:
            note_node_id = lookup(note_name) or lookup(f"{note_name} [")
            if not note_node_id:
                note_node_id = next((node["id"] for node in nodes.values() if node["type"] == "note" and note_name in node["title"]), None)
            if note_node_id:
                add_edge(edges, edge_seen, req_id, "constrained_by", note_node_id, page_start=item["page_start"], page_end=item["page_end"])
                add_edge(edges, edge_seen, class_node_id, "has_note", note_node_id, explicit=False, inference_level="low")

    for item in notes:
        note_id = lookup(f"Note {item['note_number']} [{item['title']}]")
        note_section_id = section_node_ids.get(deepest_section(nodes[note_id]["section_refs"]))
        if note_section_id:
            add_edge(edges, edge_seen, note_section_id, "has_note", note_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
            add_edge(edges, edge_seen, note_id, "part_of", note_section_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
        for match in re.findall(r"\[([A-Z]+(?:RNG)?\.\d+)\]", item["text"]):
            req_node_id = lookup(match)
            if req_node_id:
                add_edge(edges, edge_seen, req_node_id, "constrained_by", note_id, explicit=True, page_start=item["page_start"], page_end=item["page_end"])
        note_sections = section_for_index(item["start_index"], sections)
        note_section_ref = note_sections[-1] if note_sections else None
        for test in tests:
            if note_section_ref and note_section_ref in section_for_index(test["start_index"], sections):
                test_node_id = lookup(test["identifier"])
                add_edge(edges, edge_seen, test_node_id, "constrained_by", note_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
                add_edge(edges, edge_seen, lookup(test["parent_task"]), "has_note", note_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])

    for item in tables:
        table_id = lookup(f"Table {item['number']}. {item['title']}")
        table_section_ref = deepest_section(nodes[table_id]["section_refs"])
        table_section_id = section_node_ids.get(table_section_ref)
        if table_section_id:
            add_edge(edges, edge_seen, table_section_id, "has_table", table_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
            add_edge(edges, edge_seen, table_id, "part_of", table_section_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
        if "Evaluation Tests defined for" in item["title"]:
            class_match = re.search(r"CCN-(PTRNG|HPTRNG|NPTRNG|DRNG|EDRNG)", item["title"])
            if class_match:
                class_id = lookup(f"CCN-{class_match.group(1)}")
                add_edge(edges, edge_seen, class_id, "has_table", table_id, page_start=item["page_start"], page_end=item["page_end"])
                add_edge(edges, edge_seen, table_id, "summarizes", class_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
        elif "Summary of CCN-" in item["title"]:
            if lookup("Annex A: Traceability of Evaluation Tasks"):
                add_edge(edges, edge_seen, lookup("Annex A: Traceability of Evaluation Tasks"), "has_table", table_id, page_start=item["page_start"], page_end=item["page_end"])
            class_match = re.search(r"CCN-(PTRNG|HPTRNG|NPTRNG|DRNG|EDRNG)", item["title"])
            if class_match:
                owner_class = f"CCN-{class_match.group(1)}"
                for task in tasks:
                    if task["owner_class"] == owner_class:
                        add_edge(edges, edge_seen, table_id, "summarizes", lookup(task["identifier"]), explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
        else:
            for req_node_id in section_requirement_ids.get(table_section_ref, []):
                add_edge(edges, edge_seen, table_id, "summarizes", req_node_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
            for test_node_id in section_test_ids.get(table_section_ref, []):
                add_edge(edges, edge_seen, table_id, "summarizes", test_node_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
            for note_node_id in section_note_ids.get(table_section_ref, []):
                add_edge(edges, edge_seen, table_id, "has_note", note_node_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])

    for item in figures:
        figure_id = lookup(f"Figure {item['number']}. {item['title'].replace('Figure 5.', 'CCN-EDRNG Design Scheme').strip()}")
        figure_section_ref = deepest_section(nodes[figure_id]["section_refs"])
        figure_section_id = section_node_ids.get(figure_section_ref)
        if figure_section_id:
            add_edge(edges, edge_seen, figure_section_id, "has_figure", figure_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
            add_edge(edges, edge_seen, figure_id, "part_of", figure_section_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
        class_match = re.search(r"CCN-(PTRNG|HPTRNG|NPTRNG|DRNG|EDRNG)", item["title"])
        if class_match:
            class_id = lookup(f"CCN-{class_match.group(1)}")
            add_edge(edges, edge_seen, class_id, "has_figure", figure_id, page_start=item["page_start"], page_end=item["page_end"])
            add_edge(edges, edge_seen, figure_id, "summarizes", class_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])

    if lookup("Annex A: Traceability of Evaluation Tasks"):
        annex_id = lookup("Annex A: Traceability of Evaluation Tasks")
        annex_section_id = lookup("7 ANNEX A: TRACEABILITY OF EVALUATION TASKS")
        if annex_section_id:
            add_edge(edges, edge_seen, annex_id, "same_as", annex_section_id, explicit=False, inference_level="low")
        for task in tasks:
            add_edge(edges, edge_seen, annex_id, "traces", lookup(task["identifier"]), explicit=False, inference_level="low")

    for alias_id, alias_title, target_title in alias_specs:
        if lookup(alias_title) and lookup(target_title):
            add_edge(edges, edge_seen, lookup(alias_title), "alias_of", lookup(target_title), explicit=False, inference_level="low")

    manual_relations = [
        ("CCN-PTRNG", "has_component", "Analog Noise Source", True),
        ("CCN-PTRNG", "has_component", "Digitizer", True),
        ("CCN-PTRNG", "has_component", "Post-Processing Component", False),
        ("CCN-PTRNG", "has_component", "Health Tests", False),
        ("CCN-PTRNG", "has_parameter_set", "A_good", True),
        ("CCN-PTRNG", "has_parameter_set", "A_bad", True),
        ("CCN-PTRNG", "has_parameter_set", "A_real", False),
        ("Noise Source", "composed_of", "Analog Noise Source", True),
        ("Noise Source", "composed_of", "Digitizer", True),
        ("Analog Noise Source", "outputs", "Raw Random Signal", True),
        ("Digitizer", "uses", "Raw Random Signal", True),
        ("Digitizer", "outputs", "Raw Random Numbers", True),
        ("Post-Processing Component", "uses", "Raw Random Numbers", False),
        ("Post-Processing Component", "outputs", "Internal Random Numbers", False),
        ("CCN-PTRNG", "has_model", "Analog Stochastic Model", True),
        ("CCN-PTRNG", "has_model", "Digital Stochastic Model", True),
        ("Analog Stochastic Model", "based_on", "Analog Noise Source", True),
        ("Digital Stochastic Model", "based_on", "Digitizer", True),
        ("Digital Stochastic Model", "has_parameter_set", "A_good", True),
        ("Digital Stochastic Model", "has_parameter_set", "A_bad", True),
        ("Digital Stochastic Model", "has_parameter_set", "A_real", False),
        ("Health Tests", "includes", "Start-Up Test", True),
        ("Health Tests", "includes", "Online Test", True),
        ("Health Tests", "includes", "Total Failure Test", True),
        ("Online Test", "tailored_to", "Stochastic Model", True),
        ("Total Failure Test", "depends_on", "Failure Mode Analysis", False),
        ("CCN-HPTRNG", "composed_of", "CCN-PTRNG", True),
        ("CCN-HPTRNG", "composed_of", "CCN-DRNG", True),
        ("CCN-HPTRNG", "uses", "Intermediate Random Numbers", True),
        ("Compression Rate", "constrains", "CCN-HPTRNG", True),
        ("CCN-NPTRNG", "has_component", "Entropy Pool", True),
        ("CCN-NPTRNG", "has_component", "Entropy Counter", True),
        ("CCN-NPTRNG", "has_component", "Mixing Function", True),
        ("CCN-NPTRNG", "uses", "Non-Physical Noise Source", False),
        ("Entropy Counter", "tracks", "Entropy Pool", True),
        ("Mixing Function", "updates", "Entropy Pool", True),
        ("Entropy Pool", "may_coincide_with", "Internal State", True),
        ("CCN-NPTRNG", "uses_postprocessing", "CCN-DRNG", True),
        ("CCN-DRNG", "has_procedure", "Seeding Procedure", True),
        ("CCN-DRNG", "has_procedure", "Reseeding Procedure", True),
        ("CCN-DRNG", "has_function", "State Transition Function", True),
        ("CCN-DRNG", "has_function", "Output Function", True),
        ("CCN-DRNG", "has_property", "Forward Secrecy", True),
        ("CCN-DRNG", "has_property", "Backward Secrecy", True),
        ("CCN-DRNG", "has_property", "Statistical Inconspicuousness", True),
        ("CCN-DRNG", "has_property", "Security Strength", True),
        ("CCN-DRNG", "has_model", "DRNG Formal Model", True),
        ("Effective Internal State", "part_of", "Internal State", True),
        ("CCN-EDRNG", "related_to", "Enhanced Forward Secrecy", True),
        ("CCN-EDRNG", "related_to", "Enhanced Backward Secrecy", True),
        ("CCN-EDRNG", "has_property", "Security Strength", True),
        ("High-Entropy Additional Input", "related_to", "CCN-EDRNG", False),
    ]

    for source_title, rel, target_title, explicit in manual_relations:
        source_id = lookup(source_title) or ensure_seeded_entity(source_title, "concept")
        target_id = lookup(target_title) or ensure_seeded_entity(target_title, "concept")
        add_edge(edges, edge_seen, source_id, rel, target_id, explicit=explicit, inference_level="none" if explicit else "low")

    for node in nodes.values():
        if node["type"] not in {"concept", "component", "model", "property", "procedure", "function", "parameter_set"}:
            continue
        related_targets = []
        content = node.get("content", "")
        for candidate_title in canonical_term_titles:
            if candidate_title == node["title"]:
                continue
            if len(candidate_title) < 5:
                continue
            if re.search(rf"(?<![A-Za-z0-9]){re.escape(candidate_title)}(?![A-Za-z0-9])", content):
                candidate_id = lookup(candidate_title)
                if candidate_id and nodes[candidate_id]["type"] in {"concept", "component", "model", "property", "procedure", "function", "parameter_set"}:
                    related_targets.append(candidate_id)
            if len(related_targets) >= 3:
                break
        for candidate_id in related_targets:
            add_edge(edges, edge_seen, node["id"], "related_to", candidate_id, explicit=False, inference_level="low", page_start=node["page_start"], page_end=node["page_end"])

    sp_doc_id = None
    sp_parsed = {
        "sections": [],
        "named_sections": [],
        "glossary": [],
        "tables": [],
        "figures": [],
    }
    sp90a_doc_id = None
    sp90a_parsed = {
        "sections": [],
        "appendices": [],
        "glossary": [],
        "tables": [],
        "figures": [],
    }
    if sp_meta and sp_pages_index:
        sp_records = build_line_records(sp_pages)
        sp_sections = collect_sections(sp_records, min_page=5)
        sp_named_sections = collect_named_sections(sp_records, SP_NAMED_SECTIONS, min_page=59)
        sp_glossary = collect_sp_glossary_plain(sp_plain_text)
        sp_parsed = {
            "sections": sp_sections,
            "named_sections": sp_named_sections,
            "glossary": sp_glossary,
            "tables": SP_TABLES,
            "figures": SP_FIGURES,
        }

        def sp_add_node(node_id: str, title: str, node_type: str, **kwargs) -> dict:
            kwargs.setdefault("source_document", "SP 800-90B")
            kwargs.setdefault("source_file", sp_meta["source_file"])
            kwargs.setdefault("tags", [source_tag("SP 800-90B"), node_type])
            return add_node(node_id, title, node_type, **kwargs)

        def sp_lookup(title: str) -> str | None:
            return lookup(title, "SP 800-90B")

        def ensure_sp_entity(title: str, node_type: str, content: str = "", section_refs: list[str] | None = None, aliases: list[str] | None = None) -> str:
            existing = sp_lookup(title)
            if existing:
                return existing
            page, snippet = find_first_phrase_page(sp_pages, title)
            return sp_add_node(
                f"sp90b-{node_type}-{slugify(title)}",
                title,
                node_type,
                page_start=page,
                page_end=page,
                section_refs=section_refs or [],
                aliases=aliases or [],
                content=content or snippet or title,
                needs_review=not bool(content or snippet),
                explicit_relations_verified=bool(content or snippet),
            )["id"]

        sp_doc_id = sp_add_node(
            "document-sp80090b-pdf",
            "SP 800-90B Source Document",
            "document",
            page_start=1,
            page_end=sp_pages_index["page_count"],
            aliases=[
                "NIST SP 800-90B",
                "Recommendation for the Entropy Sources Used for Random Bit Generation",
                "NIST.SP.800-90B.pdf",
            ],
            content="Recommendation for the Entropy Sources Used for Random Bit Generation.",
        )["id"]

        sp_section_by_title = {}
        sp_section_by_number = {item["number"]: item for item in sp_sections if item.get("number")}
        for section in sp_sections + sp_named_sections:
            block = block_from_indices(sp_records, section["start_index"], section["end_index"])
            node = sp_add_node(
                f"sp90b-section-{slugify(section['full_title'])}",
                section["full_title"],
                section["type"],
                page_start=section["page_start"],
                page_end=section["page_end"],
                section_refs=[section["full_title"]],
                content=block["text"][:3000],
            )
            sp_section_by_title[section["full_title"]] = node["id"]

        glossary_section_id = sp_lookup("Glossary")
        for item in sp_glossary:
            node_type = classify_sp_term(item["title"])
            page, snippet = find_first_phrase_page(sp_pages, item["title"])
            sp_add_node(
                sp_lookup(item["title"]) or f"sp90b-{node_type}-{slugify(item['title'])}",
                item["title"],
                node_type,
                page_start=page,
                page_end=page,
                section_refs=["Glossary"] if glossary_section_id else [],
                content=item["text"] or snippet,
            )

        concept_section_map = {
            "Entropy Source": "2.2 The Entropy Source Model",
            "Noise Source": "2.2.1 Noise Source",
            "Conditioning Component": "2.2.2 Conditioning Component",
            "Health Tests": "2.2.3 Health Tests",
            "GetEntropy": "2.3.1 GetEntropy: An Interface to the Entropy Source",
            "GetNoise": "2.3.2 GetNoise: An Interface to the Noise Source",
            "HealthTest": "2.3.3 HealthTest: An Interface to the Entropy Source",
            "IID track": "3.1.2 Determining the track: IID track vs. non-IID track",
            "Non-IID track": "3.1.2 Determining the track: IID track vs. non-IID track",
            "Restart Tests": "3.1.4 Restart Tests",
            "Vetted Conditioning Component": "3.1.5.1 Using Vetted Conditioning Components",
            "Non-vetted Conditioning Component": "3.1.5.2 Using Non-vetted Conditioning Components",
            "Output_Entropy": "3.1.5.1.2 Entropy Assessment using Vetted Conditioning Components",
            "Min-entropy": "2.1 Min-Entropy",
            "Raw data": "2.2.1 Noise Source",
            "Repetition Count Test": "4.4.1 Repetition Count Test",
            "Adaptive Proportion Test": "4.4.2 Adaptive Proportion Test",
            "Validation Process": "3.1 Validation Process",
            "Data Collection": "3.1.1 Data Collection",
            "Narrowest internal width": "The Narrowest Internal Width",
            "Start-up testing": "4.2 Types of Health Tests",
            "Continuous test": "4.2 Types of Health Tests",
            "On-demand test": "4.2 Types of Health Tests",
        }

        for title, node_type in SP_REQUIRED_CONCEPTS:
            section_ref = concept_section_map.get(title)
            section_id = sp_section_by_title.get(section_ref) if section_ref else None
            section_refs = [section_ref] if section_ref else []
            content = nodes[section_id]["content"] if section_id else ""
            ensure_sp_entity(title, node_type, content=content, section_refs=section_refs)

        sp_figure_ids = {}
        for number, title in SP_FIGURES:
            page, snippet = find_first_phrase_page(sp_pages, f"Figure {number} {title}")
            if page is None:
                page, snippet = find_first_phrase_page(sp_pages, title)
            figure_id = sp_add_node(
                f"sp90b-figure-{number:02d}",
                f"Figure {number}. {title}",
                "figure",
                page_start=page,
                page_end=page,
                section_refs=section_for_index(next((idx for idx, record in enumerate(sp_records) if record['page'] == page), 0), sp_sections) if page else [],
                content=snippet or title,
            )["id"]
            sp_figure_ids[number] = figure_id

        sp_table_ids = {}
        for number, title in SP_TABLES:
            page, snippet = find_first_phrase_page(sp_pages, f"Table {number} {title}")
            if page is None:
                page, snippet = find_first_phrase_page(sp_pages, title)
            table_id = sp_add_node(
                f"sp90b-table-{number:02d}",
                f"Table {number}. {title}",
                "table",
                page_start=page,
                page_end=page,
                section_refs=section_for_index(next((idx for idx, record in enumerate(sp_records) if record['page'] == page), 0), sp_sections) if page else [],
                content=snippet or title,
            )["id"]
            sp_table_ids[number] = table_id

        add_edge(edges, edge_seen, sp_doc_id, "references", lookup("SP 800-90B"), explicit=False, inference_level="low")
        add_edge(edges, edge_seen, lookup("SP 800-90B"), "references", sp_doc_id, explicit=False, inference_level="low")

        for section in sp_sections:
            section_id = sp_lookup(section["full_title"])
            parent_section_id = None
            if "." in section["number"]:
                parts = section["number"].split(".")
                while len(parts) > 1:
                    parts = parts[:-1]
                    candidate = ".".join(parts)
                    if candidate in sp_section_by_number:
                        parent_section_id = sp_lookup(sp_section_by_number[candidate]["full_title"])
                        break
            if parent_section_id:
                add_edge(edges, edge_seen, parent_section_id, "has_section", section_id, page_start=section["page_start"], page_end=section["page_end"])
                add_edge(edges, edge_seen, section_id, "part_of", parent_section_id, explicit=False, inference_level="low", page_start=section["page_start"], page_end=section["page_end"])
            else:
                add_edge(edges, edge_seen, sp_doc_id, "has_section", section_id, page_start=section["page_start"], page_end=section["page_end"])
            add_edge(edges, edge_seen, section_id, "described_in", sp_doc_id, page_start=section["page_start"], page_end=section["page_end"])

        for section in sp_named_sections:
            section_id = sp_lookup(section["full_title"])
            add_edge(edges, edge_seen, sp_doc_id, "has_section", section_id, page_start=section["page_start"], page_end=section["page_end"])
            add_edge(edges, edge_seen, section_id, "described_in", sp_doc_id, page_start=section["page_start"], page_end=section["page_end"])

        for item in sp_glossary:
            node_id = sp_lookup(item["title"])
            if glossary_section_id and node_id:
                add_edge(edges, edge_seen, sp_doc_id, "has_glossary_term", node_id, explicit=False, inference_level="low")
                add_edge(edges, edge_seen, glossary_section_id, "has_glossary_term", node_id, explicit=False, inference_level="low")
                add_edge(edges, edge_seen, node_id, "part_of", glossary_section_id, explicit=False, inference_level="low")

        sp_entropy_source_id = sp_lookup("Entropy Source")
        sp_noise_source_id = sp_lookup("Noise Source")
        sp_conditioning_id = sp_lookup("Conditioning Component")
        sp_health_tests_id = sp_lookup("Health Tests")
        sp_startup_id = sp_lookup("Start-up testing")
        sp_continuous_id = sp_lookup("Continuous test")
        sp_ondemand_id = sp_lookup("On-demand test")
        sp_getentropy_id = sp_lookup("GetEntropy")
        sp_getnoise_id = sp_lookup("GetNoise")
        sp_healthtest_id = sp_lookup("HealthTest")
        sp_iid_id = sp_lookup("IID track")
        sp_non_iid_id = sp_lookup("Non-IID track")
        sp_restart_id = sp_lookup("Restart Tests")
        sp_vetted_id = sp_lookup("Vetted Conditioning Component")
        sp_non_vetted_id = sp_lookup("Non-vetted Conditioning Component")
        sp_niw_id = sp_lookup("Narrowest internal width")
        sp_output_entropy_id = sp_lookup("Output_Entropy")
        sp_min_entropy_id = sp_lookup("Min-entropy")
        sp_raw_data_id = sp_lookup("Raw data")
        sp_rct_id = sp_lookup("Repetition Count Test")
        sp_apt_id = sp_lookup("Adaptive Proportion Test")
        sp_validation_process_id = sp_lookup("Validation Process")
        sp_data_collection_id = sp_lookup("Data Collection")

        add_edge(edges, edge_seen, sp_doc_id, "defines", sp_entropy_source_id)
        add_edge(edges, edge_seen, sp_doc_id, "defines", sp_noise_source_id)
        add_edge(edges, edge_seen, sp_doc_id, "defines", sp_conditioning_id)
        add_edge(edges, edge_seen, sp_doc_id, "defines", sp_health_tests_id)
        add_edge(edges, edge_seen, sp_entropy_source_id, "composed_of", sp_noise_source_id, explicit=True)
        add_edge(edges, edge_seen, sp_entropy_source_id, "composed_of", sp_conditioning_id, explicit=True)
        add_edge(edges, edge_seen, sp_entropy_source_id, "composed_of", sp_health_tests_id, explicit=True)
        add_edge(edges, edge_seen, sp_noise_source_id, "outputs", sp_raw_data_id, explicit=True)
        add_edge(edges, edge_seen, sp_conditioning_id, "uses", sp_raw_data_id, explicit=True)
        add_edge(edges, edge_seen, sp_health_tests_id, "includes", sp_startup_id, explicit=True)
        add_edge(edges, edge_seen, sp_health_tests_id, "includes", sp_continuous_id, explicit=True)
        add_edge(edges, edge_seen, sp_health_tests_id, "includes", sp_ondemand_id, explicit=True)
        add_edge(edges, edge_seen, sp_continuous_id, "includes", sp_rct_id, explicit=True)
        add_edge(edges, edge_seen, sp_continuous_id, "includes", sp_apt_id, explicit=True)
        add_edge(edges, edge_seen, sp_getentropy_id, "uses", sp_entropy_source_id, explicit=True)
        add_edge(edges, edge_seen, sp_getnoise_id, "uses", sp_noise_source_id, explicit=True)
        add_edge(edges, edge_seen, sp_getnoise_id, "outputs", sp_raw_data_id, explicit=True)
        add_edge(edges, edge_seen, sp_healthtest_id, "uses", sp_health_tests_id, explicit=True)
        add_edge(edges, edge_seen, sp_validation_process_id, "includes", sp_data_collection_id, explicit=True)
        add_edge(edges, edge_seen, sp_validation_process_id, "includes", sp_iid_id, explicit=True)
        add_edge(edges, edge_seen, sp_validation_process_id, "includes", sp_non_iid_id, explicit=True)
        add_edge(edges, edge_seen, sp_validation_process_id, "includes", sp_restart_id, explicit=True)
        add_edge(edges, edge_seen, sp_validation_process_id, "includes", sp_vetted_id, explicit=False, inference_level="low")
        add_edge(edges, edge_seen, sp_validation_process_id, "includes", sp_non_vetted_id, explicit=False, inference_level="low")
        add_edge(edges, edge_seen, sp_vetted_id, "related_to", sp_conditioning_id, explicit=False, inference_level="low")
        add_edge(edges, edge_seen, sp_non_vetted_id, "related_to", sp_conditioning_id, explicit=False, inference_level="low")
        add_edge(edges, edge_seen, sp_output_entropy_id, "uses", sp_niw_id, explicit=True)
        add_edge(edges, edge_seen, sp_output_entropy_id, "uses", sp_min_entropy_id, explicit=True)
        add_edge(edges, edge_seen, sp_min_entropy_id, "described_in", sp_lookup("2.1 Min-Entropy"), explicit=False, inference_level="low")

        section_entity_links = [
            ("2.2 The Entropy Source Model", "has_component", "Entropy Source"),
            ("2.2 The Entropy Source Model", "has_component", "Noise Source"),
            ("2.2 The Entropy Source Model", "has_component", "Conditioning Component"),
            ("2.2 The Entropy Source Model", "has_component", "Health Tests"),
            ("2.2.1 Noise Source", "has_component", "Noise Source"),
            ("2.2.1 Noise Source", "defines", "Raw data"),
            ("2.2.2 Conditioning Component", "has_component", "Conditioning Component"),
            ("2.2.3 Health Tests", "has_component", "Health Tests"),
            ("2.2.3 Health Tests", "includes", "Start-up testing"),
            ("2.2.3 Health Tests", "includes", "Continuous test"),
            ("2.2.3 Health Tests", "includes", "On-demand test"),
            ("2.3.1 GetEntropy: An Interface to the Entropy Source", "defines", "GetEntropy"),
            ("2.3.2 GetNoise: An Interface to the Noise Source", "defines", "GetNoise"),
            ("2.3.3 HealthTest: An Interface to the Entropy Source", "defines", "HealthTest"),
            ("3.1 Validation Process", "defines", "Validation Process"),
            ("3.1.1 Data Collection", "defines", "Data Collection"),
            ("3.1.2 Determining the track: IID track vs. non-IID track", "defines", "IID track"),
            ("3.1.2 Determining the track: IID track vs. non-IID track", "defines", "Non-IID track"),
            ("3.1.4 Restart Tests", "defines", "Restart Tests"),
            ("3.1.5.1 Using Vetted Conditioning Components", "defines", "Vetted Conditioning Component"),
            ("3.1.5.2 Using Non-vetted Conditioning Components", "defines", "Non-vetted Conditioning Component"),
            ("3.1.5.1.2 Entropy Assessment using Vetted Conditioning Components", "defines", "Output_Entropy"),
            ("4.4.1 Repetition Count Test", "defines", "Repetition Count Test"),
            ("4.4.2 Adaptive Proportion Test", "defines", "Adaptive Proportion Test"),
            ("The Narrowest Internal Width", "defines", "Narrowest internal width"),
        ]
        for section_title, rel, entity_title in section_entity_links:
            section_id = sp_lookup(section_title)
            entity_id = sp_lookup(entity_title)
            if section_id and entity_id:
                add_edge(edges, edge_seen, section_id, rel, entity_id, explicit=False, inference_level="low")
                add_edge(edges, edge_seen, entity_id, "described_in", section_id, explicit=False, inference_level="low")

        if sp_lookup("4.2 Types of Health Tests"):
            health_type_section = sp_lookup("4.2 Types of Health Tests")
            for title in ["Start-up testing", "Continuous test", "On-demand test"]:
                entity_id = sp_lookup(title)
                if entity_id:
                    add_edge(edges, edge_seen, health_type_section, "includes", entity_id, explicit=True)
                    add_edge(edges, edge_seen, entity_id, "described_in", health_type_section, explicit=False, inference_level="low")

        if 1 in sp_figure_ids:
            add_edge(edges, edge_seen, sp_lookup("2.2 The Entropy Source Model"), "has_figure", sp_figure_ids[1], explicit=False, inference_level="low")
            for title in ["Entropy Source", "Noise Source", "Conditioning Component", "Health Tests"]:
                entity_id = sp_lookup(title)
                if entity_id:
                    add_edge(edges, edge_seen, sp_figure_ids[1], "summarizes", entity_id, explicit=False, inference_level="low")
        if 2 in sp_figure_ids:
            add_edge(edges, edge_seen, sp_lookup("3.1 Validation Process"), "has_figure", sp_figure_ids[2], explicit=False, inference_level="low")
            for title in ["Validation Process", "IID track", "Non-IID track", "Restart Tests", "Vetted Conditioning Component", "Non-vetted Conditioning Component"]:
                entity_id = sp_lookup(title)
                if entity_id:
                    add_edge(edges, edge_seen, sp_figure_ids[2], "summarizes", entity_id, explicit=False, inference_level="low")
        if 3 in sp_figure_ids:
            add_edge(edges, edge_seen, sp_lookup("3.1.5 Entropy Estimation for Entropy Sources Using a Conditioning Component"), "has_figure", sp_figure_ids[3], explicit=False, inference_level="low")
            for title in ["Conditioning Component", "Narrowest internal width", "Output_Entropy"]:
                entity_id = sp_lookup(title)
                if entity_id:
                    add_edge(edges, edge_seen, sp_figure_ids[3], "summarizes", entity_id, explicit=False, inference_level="low")
        if 4 in sp_figure_ids:
            add_edge(edges, edge_seen, sp_lookup("5.1 Permutation Testing"), "has_figure", sp_figure_ids[4], explicit=False, inference_level="low")
            add_edge(edges, edge_seen, sp_figure_ids[4], "summarizes", sp_lookup("IID track"), explicit=False, inference_level="low")
        if 5 in sp_figure_ids:
            add_edge(edges, edge_seen, sp_lookup("5.1 Permutation Testing"), "has_figure", sp_figure_ids[5], explicit=False, inference_level="low")
            add_edge(edges, edge_seen, sp_figure_ids[5], "summarizes", sp_lookup("IID track"), explicit=False, inference_level="low")

        if 1 in sp_table_ids:
            add_edge(edges, edge_seen, sp_lookup("3.1.5.1.1 List of Vetted Conditioning Components"), "has_table", sp_table_ids[1], explicit=False, inference_level="low")
            for title in ["Vetted Conditioning Component", "Narrowest internal width", "Conditioning Component"]:
                entity_id = sp_lookup(title)
                if entity_id:
                    add_edge(edges, edge_seen, sp_table_ids[1], "summarizes", entity_id, explicit=False, inference_level="low")
        if 2 in sp_table_ids:
            add_edge(edges, edge_seen, sp_lookup("4.4.2 Adaptive Proportion Test"), "has_table", sp_table_ids[2], explicit=False, inference_level="low")
            add_edge(edges, edge_seen, sp_table_ids[2], "summarizes", sp_apt_id, explicit=False, inference_level="low")
            add_edge(edges, edge_seen, sp_table_ids[2], "summarizes", sp_continuous_id, explicit=False, inference_level="low")
        if 3 in sp_table_ids:
            add_edge(edges, edge_seen, sp_lookup("Table 3. Plocal values for different r values when L=1 000 000."), "part_of", sp_lookup("References"), explicit=False, inference_level="low")

        crosswalk_specs_pending = [
            ("standard-sp-800-90b", "references", sp_doc_id, False, "low", "MEGA cites SP 800-90B; this node links the MEGA standard reference to the ingested SP 800-90B source document."),
        ]
    else:
        crosswalk_specs_pending = []

    if sp90a_meta and sp90a_pages_index:
        sp90a_records = build_line_records(sp90a_pages)
        sp90a_sections = collect_sections(sp90a_records, min_page=12)
        normalized_sp90a_sections = []
        for section in sp90a_sections:
            if section["number"] not in SP90A_SECTION_NUMBER_TITLES:
                continue
            normalized = dict(section)
            expected_full_title = SP90A_SECTION_NUMBER_TITLES[section["number"]]
            normalized["full_title"] = expected_full_title
            normalized["title"] = expected_full_title.split(" ", 1)[1]
            normalized_sp90a_sections.append(normalized)
        sp90a_sections = normalized_sp90a_sections
        sp90a_appendices = collect_named_sections(sp90a_records, SP90A_APPENDICES, min_page=70)
        sp90a_glossary = collect_sp90a_terms(sp90a_records, sp90a_sections)
        sp90a_parsed = {
            "sections": sp90a_sections,
            "appendices": sp90a_appendices,
            "glossary": sp90a_glossary,
            "tables": SP90A_TABLES,
            "figures": SP90A_FIGURES,
        }

        def sp90a_add_node(node_id: str, title: str, node_type: str, **kwargs) -> dict:
            kwargs.setdefault("source_document", "SP 800-90A Rev. 1")
            kwargs.setdefault("source_file", sp90a_meta["source_file"])
            kwargs.setdefault("tags", [source_tag("SP 800-90A Rev. 1"), node_type])
            return add_node(node_id, title, node_type, **kwargs)

        def sp90a_lookup(title: str) -> str | None:
            return lookup(title, "SP 800-90A Rev. 1")

        def ensure_sp90a_entity(
            title: str,
            node_type: str,
            content: str = "",
            section_refs: list[str] | None = None,
            aliases: list[str] | None = None,
            page_start: int | None = None,
            page_end: int | None = None,
        ) -> str:
            existing = sp90a_lookup(title)
            if existing:
                node = nodes[existing]
                if node["type"] == "concept" and node_type != "concept":
                    node["type"] = node_type
                merged_aliases = sorted(set(node.get("aliases", []) + (aliases or [])))
                node["aliases"] = merged_aliases
                if content and len(content) > len(node.get("content", "")):
                    node["content"] = content
                if section_refs:
                    node["section_refs"] = sorted(set(node.get("section_refs", []) + section_refs))
                if page_start and not node.get("page_start"):
                    node["page_start"] = page_start
                if page_end and not node.get("page_end"):
                    node["page_end"] = page_end
                return existing
            found_page, snippet = find_first_phrase_page(sp90a_pages, title)
            return sp90a_add_node(
                f"sp90a-{node_type}-{slugify(title)}",
                title,
                node_type,
                page_start=page_start or found_page,
                page_end=page_end or found_page,
                section_refs=section_refs or [],
                aliases=aliases or [],
                content=content or snippet or title,
                needs_review=not bool(content or snippet),
                explicit_relations_verified=bool(content or snippet),
            )["id"]

        sp90a_doc_id = sp90a_add_node(
            "document-sp80090a-pdf",
            "SP 800-90A",
            "document",
            page_start=1,
            page_end=sp90a_pages_index["page_count"],
            aliases=[
                "SP 800-90A Rev. 1",
                "Recommendation for Random Number Generation Using Deterministic RBGs",
                "NIST.SP.800-90Ar1.pdf",
            ],
            content="Recommendation for Random Number Generation Using Deterministic RBGs.",
        )["id"]

        sp90a_section_by_title = {}
        sp90a_section_by_number = {item["number"]: item for item in sp90a_sections if item.get("number")}
        for section in sp90a_sections:
            block = block_from_indices(sp90a_records, section["start_index"], section["end_index"])
            node = sp90a_add_node(
                f"sp90a-section-{slugify(section['full_title'])}",
                section["full_title"],
                section["type"],
                page_start=section["page_start"],
                page_end=section["page_end"],
                section_refs=[section["full_title"]],
                content=block["text"][:3000],
            )
            sp90a_section_by_title[section["full_title"]] = node["id"]

        for appendix in sp90a_appendices:
            page, snippet = find_first_phrase_page(sp90a_pages, appendix["full_title"])
            node = sp90a_add_node(
                f"sp90a-annex-{slugify(appendix['full_title'])}",
                appendix["full_title"],
                "annex",
                page_start=page or appendix["page_start"],
                page_end=page or appendix["page_end"],
                section_refs=[appendix["full_title"]],
                content=snippet or appendix["full_title"],
            )
            sp90a_section_by_title[appendix["full_title"]] = node["id"]

        for item in sp90a_glossary:
            node_type = classify_sp90a_term(item["title"])
            sp90a_add_node(
                sp90a_lookup(item["title"]) or f"sp90a-{node_type}-{slugify(item['title'])}",
                item["title"],
                node_type,
                page_start=item["page_start"],
                page_end=item["page_end"],
                section_refs=["4 Terms and Definitions"],
                aliases=item.get("aliases", []),
                content=item["text"],
            )

        concept_section_map = {
            "DRBG": "7 Functional Model of a DRBG",
            "DRBG Mechanism": "4 Terms and Definitions",
            "DRBG Mechanism Boundary": "8.5 DRBG Mechanism Boundaries",
            "Distributed DRBG Mechanism Sub-Boundary": "8.5 DRBG Mechanism Boundaries",
            "Entropy Input": "7.1 Entropy Input",
            "Randomness Source": "8.6.5 Randomness Source",
            "Entropy Source": "4 Terms and Definitions",
            "Approved Entropy Source": "4 Terms and Definitions",
            "Live Entropy Source": "4 Terms and Definitions",
            "Nonce": "8.6.7 Nonce",
            "Personalization String": "8.7.1 Personalization String",
            "Additional Input": "8.7.2 Additional Input",
            "Fresh Entropy": "4 Terms and Definitions",
            "Seed": "8.6 Seeds",
            "Seed Material": "8.6.1 Seed Construction for Instantiation",
            "Seed Period": "4 Terms and Definitions",
            "Seedlife": "4 Terms and Definitions",
            "Internal State": "7.3 The Internal State",
            "Working State": "7.3 The Internal State",
            "Security Strength": "8.4 Security Strengths Supported by an Instantiation",
            "Prediction Resistance": "8.8 Prediction Resistance and Backtracking Resistance",
            "Backtracking Resistance": "8.8 Prediction Resistance and Backtracking Resistance",
            "Secure Channel": "8.5 DRBG Mechanism Boundaries",
            "Instantiate Function": "9.1 Instantiating a DRBG",
            "Reseed Function": "9.2 Reseeding a DRBG Instantiation",
            "Generate Function": "9.3.1 The Generate Function",
            "Uninstantiate Function": "9.4 Removing a DRBG Instantiation",
            "Health Test Function": "8.1 DRBG Mechanism Functions",
            "Hash_DRBG": "10.1.1 Hash_DRBG",
            "HMAC_DRBG": "10.1.2 HMAC_DRBG",
            "CTR_DRBG": "10.2.1 CTR_DRBG",
            "Hash_df": "10.3.1 Derivation Function Using a Hash Function (Hash_df)",
            "Block_Cipher_df": "10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)",
            "BCC": "10.3.3 BCC and Block_Encrypt",
            "Block_Encrypt": "10.3.3 BCC and Block_Encrypt",
            "HMAC_DRBG_Update": "10.1.2.2 The HMAC_DRBG Update Function (Update)",
            "CTR_DRBG_Update": "10.2.1.2 The Update Function (CTR_DRBG_Update)",
            "Implementation Validation Testing": "11.2 Implementation Validation Testing",
            "Minimal Documentation Requirements": "11.1 Minimal Documentation Requirements",
            "Health Testing": "11.3 Health Testing",
            "Known Answer Testing": "11.3.1 Known Answer Testing",
            "Instantiate Testing": "11.3.2 Testing the Instantiate Function",
            "Generate Testing": "11.3.3 Testing the Generate Function",
            "Reseed Testing": "11.3.4 Testing the Reseed Function",
            "Uninstantiate Testing": "11.3.5 Testing the Uninstantiate Function",
            "Error Handling": "11.4 Error Handling",
            "Catastrophic Error": "11.4.2 Errors Encountered During Health Testing",
            "Error State": "11.4.2 Errors Encountered During Health Testing",
        }

        for title, node_type in SP90A_REQUIRED_CONCEPTS:
            section_ref = concept_section_map.get(title)
            section_id = sp90a_section_by_title.get(section_ref) if section_ref else None
            section_refs = [section_ref] if section_ref else []
            content = nodes[section_id]["content"] if section_id else ""
            ensure_sp90a_entity(title, node_type, content=content, section_refs=section_refs)

        sp90a_figure_ids = {}
        for number, title in SP90A_FIGURES:
            page, snippet = find_first_phrase_page(sp90a_pages, f"Figure {number}: {title}")
            if page is None:
                page, snippet = find_first_phrase_page(sp90a_pages, title)
            figure_id = sp90a_add_node(
                f"sp90a-figure-{number:02d}",
                f"Figure {number}. {title}",
                "figure",
                page_start=page,
                page_end=page,
                section_refs=section_for_index(next((idx for idx, record in enumerate(sp90a_records) if record['page'] == page), 0), sp90a_sections) if page else [],
                content=snippet or title,
            )["id"]
            sp90a_figure_ids[number] = figure_id

        sp90a_table_ids = {}
        for number, title in SP90A_TABLES:
            page, snippet = find_first_phrase_page(sp90a_pages, f"Table {number}: {title}")
            if page is None:
                page, snippet = find_first_phrase_page(sp90a_pages, title)
            table_id = sp90a_add_node(
                f"sp90a-table-{number:02d}",
                f"Table {number}. {title}",
                "table",
                page_start=page,
                page_end=page,
                section_refs=section_for_index(next((idx for idx, record in enumerate(sp90a_records) if record['page'] == page), 0), sp90a_sections) if page else [],
                content=snippet or title,
            )["id"]
            sp90a_table_ids[number] = table_id

        for section in sp90a_sections:
            section_id = sp90a_lookup(section["full_title"])
            parent_section_id = None
            if "." in section["number"]:
                parts = section["number"].split(".")
                while len(parts) > 1:
                    parts = parts[:-1]
                    candidate = ".".join(parts)
                    if candidate in sp90a_section_by_number:
                        parent_section_id = sp90a_lookup(sp90a_section_by_number[candidate]["full_title"])
                        break
            if parent_section_id:
                add_edge(edges, edge_seen, parent_section_id, "has_section", section_id, page_start=section["page_start"], page_end=section["page_end"])
                add_edge(edges, edge_seen, section_id, "part_of", parent_section_id, explicit=False, inference_level="low", page_start=section["page_start"], page_end=section["page_end"])
            else:
                add_edge(edges, edge_seen, sp90a_doc_id, "has_section", section_id, page_start=section["page_start"], page_end=section["page_end"])
            add_edge(edges, edge_seen, section_id, "described_in", sp90a_doc_id, page_start=section["page_start"], page_end=section["page_end"])

        for appendix in sp90a_appendices:
            appendix_id = sp90a_lookup(appendix["full_title"])
            add_edge(edges, edge_seen, sp90a_doc_id, "has_section", appendix_id, page_start=appendix["page_start"], page_end=appendix["page_end"])
            add_edge(edges, edge_seen, appendix_id, "described_in", sp90a_doc_id, page_start=appendix["page_start"], page_end=appendix["page_end"])

        term_section_id = sp90a_lookup("4 Terms and Definitions")
        for item in sp90a_glossary:
            node_id = sp90a_lookup(item["title"])
            add_edge(edges, edge_seen, sp90a_doc_id, "has_glossary_term", node_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
            if term_section_id:
                add_edge(edges, edge_seen, term_section_id, "has_glossary_term", node_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])
                add_edge(edges, edge_seen, node_id, "part_of", term_section_id, explicit=False, inference_level="low", page_start=item["page_start"], page_end=item["page_end"])

        # Add a missing SP 800-90B bridge node that SP 800-90A depends on explicitly.
        sp90b_entropy_output_id = None
        if sp_doc_id:
            sp90b_entropy_output_id = lookup("Entropy Source Output", "SP 800-90B")
            if not sp90b_entropy_output_id:
                output_section_ref = "2.2.2 Conditioning Component"
                output_section_id = lookup(output_section_ref, "SP 800-90B")
                output_content = nodes[output_section_id]["content"] if output_section_id else "The output from the entropy source is the output of the conditioning component when present."
                sp90b_entropy_output_id = add_node(
                    "sp90b-concept-entropy-source-output",
                    "Entropy Source Output",
                    "concept",
                    source_document="SP 800-90B",
                    source_file=sp_meta["source_file"],
                    page_start=nodes[output_section_id]["page_start"] if output_section_id else 29,
                    page_end=nodes[output_section_id]["page_end"] if output_section_id else 29,
                    section_refs=[output_section_ref],
                    content=output_content,
                    tags=[source_tag("SP 800-90B"), "concept"],
                )["id"]
                add_edge(edges, edge_seen, lookup("Entropy Source", "SP 800-90B"), "outputs", sp90b_entropy_output_id, explicit=False, inference_level="low")
                add_edge(edges, edge_seen, lookup("GetEntropy", "SP 800-90B"), "outputs", sp90b_entropy_output_id, explicit=False, inference_level="low")
                if output_section_id:
                    add_edge(edges, edge_seen, output_section_id, "defines", sp90b_entropy_output_id, explicit=False, inference_level="low")
                    add_edge(edges, edge_seen, sp90b_entropy_output_id, "described_in", output_section_id, explicit=False, inference_level="low")

        drbg_id = sp90a_lookup("DRBG")
        mechanism_id = sp90a_lookup("DRBG Mechanism")
        entropy_input_id = sp90a_lookup("Entropy Input")
        randomness_source_id = sp90a_lookup("Randomness Source")
        nonce_id = sp90a_lookup("Nonce")
        personalization_id = sp90a_lookup("Personalization String")
        additional_input_id = sp90a_lookup("Additional Input")
        internal_state_id = sp90a_lookup("Internal State")
        working_state_id = sp90a_lookup("Working State")
        seed_id = sp90a_lookup("Seed")
        seed_material_id = sp90a_lookup("Seed Material")
        fresh_entropy_id = sp90a_lookup("Fresh Entropy")
        prediction_resistance_id = sp90a_lookup("Prediction Resistance")
        backtracking_resistance_id = sp90a_lookup("Backtracking Resistance")
        secure_channel_id = sp90a_lookup("Secure Channel")
        boundary_id = sp90a_lookup("DRBG Mechanism Boundary")
        distributed_boundary_id = sp90a_lookup("Distributed DRBG Mechanism Sub-Boundary")
        instantiate_function_id = sp90a_lookup("Instantiate Function")
        reseed_function_id = sp90a_lookup("Reseed Function")
        generate_function_id = sp90a_lookup("Generate Function")
        uninstantiate_function_id = sp90a_lookup("Uninstantiate Function")
        health_test_function_id = sp90a_lookup("Health Test Function")
        hash_drbg_id = sp90a_lookup("Hash_DRBG")
        hmac_drbg_id = sp90a_lookup("HMAC_DRBG")
        ctr_drbg_id = sp90a_lookup("CTR_DRBG")
        hash_df_id = sp90a_lookup("Hash_df")
        block_cipher_df_id = sp90a_lookup("Block_Cipher_df")
        bcc_id = sp90a_lookup("BCC")
        block_encrypt_id = sp90a_lookup("Block_Encrypt")
        hmac_update_id = sp90a_lookup("HMAC_DRBG_Update")
        ctr_update_id = sp90a_lookup("CTR_DRBG_Update")
        validation_testing_id = sp90a_lookup("Implementation Validation Testing")
        min_doc_id = sp90a_lookup("Minimal Documentation Requirements")
        health_testing_id = sp90a_lookup("Health Testing")
        kat_id = sp90a_lookup("Known Answer Testing")
        instantiate_testing_id = sp90a_lookup("Instantiate Testing")
        generate_testing_id = sp90a_lookup("Generate Testing")
        reseed_testing_id = sp90a_lookup("Reseed Testing")
        uninstantiate_testing_id = sp90a_lookup("Uninstantiate Testing")
        error_handling_id = sp90a_lookup("Error Handling")
        catastrophic_error_id = sp90a_lookup("Catastrophic Error")
        error_state_id = sp90a_lookup("Error State")

        add_edge(edges, edge_seen, sp90a_doc_id, "defines", mechanism_id)
        add_edge(edges, edge_seen, sp90a_doc_id, "related_to", sp_doc_id, explicit=False, inference_level="low")
        add_edge(edges, edge_seen, sp90a_doc_id, "related_to", lookup("SP 800-90C"), explicit=False, inference_level="low")
        add_edge(edges, edge_seen, lookup("SP 800-90A"), "references", sp90a_doc_id, explicit=False, inference_level="low")
        add_edge(edges, edge_seen, sp90a_doc_id, "references", lookup("SP 800-90A"), explicit=False, inference_level="low")

        add_edge(edges, edge_seen, drbg_id, "uses", mechanism_id, explicit=True)
        add_edge(edges, edge_seen, drbg_id, "uses", randomness_source_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_input", entropy_input_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_input", nonce_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_input", personalization_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_input", additional_input_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_function", instantiate_function_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_function", reseed_function_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_function", generate_function_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_function", uninstantiate_function_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_function", health_test_function_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_state_component", internal_state_id, explicit=True)
        add_edge(edges, edge_seen, internal_state_id, "has_state_component", working_state_id, explicit=True)
        add_edge(edges, edge_seen, seed_id, "depends_on", entropy_input_id, explicit=True)
        add_edge(edges, edge_seen, seed_id, "depends_on", seed_material_id, explicit=False, inference_level="low")
        add_edge(edges, edge_seen, seed_id, "may_depend_on", nonce_id, explicit=True)
        add_edge(edges, edge_seen, seed_id, "may_depend_on", personalization_id, explicit=True)
        add_edge(edges, edge_seen, seed_material_id, "includes", entropy_input_id, explicit=True)
        add_edge(edges, edge_seen, seed_material_id, "includes", nonce_id, explicit=True)
        add_edge(edges, edge_seen, seed_material_id, "includes", personalization_id, explicit=False, inference_level="low")
        add_edge(edges, edge_seen, reseed_function_id, "reseeds_with", entropy_input_id, explicit=True)
        add_edge(edges, edge_seen, reseed_function_id, "uses", additional_input_id, explicit=False, inference_level="low")
        add_edge(edges, edge_seen, prediction_resistance_id, "depends_on", fresh_entropy_id, explicit=True)
        add_edge(edges, edge_seen, boundary_id, "protects", internal_state_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_boundary", boundary_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_boundary", distributed_boundary_id, explicit=False, inference_level="low")
        add_edge(edges, edge_seen, distributed_boundary_id, "requires", secure_channel_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_mechanism", hash_drbg_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_mechanism", hmac_drbg_id, explicit=True)
        add_edge(edges, edge_seen, mechanism_id, "has_mechanism", ctr_drbg_id, explicit=True)
        add_edge(edges, edge_seen, hash_drbg_id, "uses", hash_df_id, explicit=True)
        add_edge(edges, edge_seen, hmac_drbg_id, "uses", hmac_update_id, explicit=True)
        add_edge(edges, edge_seen, ctr_drbg_id, "may_use", block_cipher_df_id, explicit=True)
        add_edge(edges, edge_seen, ctr_drbg_id, "uses", ctr_update_id, explicit=True)
        add_edge(edges, edge_seen, block_cipher_df_id, "uses", bcc_id, explicit=True)
        add_edge(edges, edge_seen, bcc_id, "uses", block_encrypt_id, explicit=True)
        add_edge(edges, edge_seen, randomness_source_id, "produces", entropy_input_id, explicit=True)
        add_edge(edges, edge_seen, health_testing_id, "includes", kat_id, explicit=True)
        add_edge(edges, edge_seen, health_testing_id, "includes", instantiate_testing_id, explicit=True)
        add_edge(edges, edge_seen, health_testing_id, "includes", generate_testing_id, explicit=True)
        add_edge(edges, edge_seen, health_testing_id, "includes", reseed_testing_id, explicit=True)
        add_edge(edges, edge_seen, health_testing_id, "includes", uninstantiate_testing_id, explicit=True)
        add_edge(edges, edge_seen, kat_id, "tests", instantiate_function_id, explicit=True)
        add_edge(edges, edge_seen, kat_id, "tests", generate_function_id, explicit=True)
        add_edge(edges, edge_seen, kat_id, "tests", reseed_function_id, explicit=True)
        add_edge(edges, edge_seen, kat_id, "tests", uninstantiate_function_id, explicit=False, inference_level="low")
        add_edge(edges, edge_seen, error_handling_id, "includes", catastrophic_error_id, explicit=True)
        add_edge(edges, edge_seen, catastrophic_error_id, "leads_to", error_state_id, explicit=True)

        mechanism_state_sections = {
            "Hash_DRBG": ("10.1.1.1 Hash_DRBG Internal State", ["V", "C", "reseed_counter"]),
            "HMAC_DRBG": ("10.1.2.1 HMAC_DRBG Internal State", ["V", "Key", "reseed_counter"]),
            "CTR_DRBG": ("10.2.1.1 CTR_DRBG Internal State", ["V", "Key", "reseed_counter"]),
        }
        for mechanism_title, (section_ref, state_names) in mechanism_state_sections.items():
            mechanism_node_id = sp90a_lookup(mechanism_title)
            section_id = sp90a_section_by_title.get(section_ref)
            section_content = nodes[section_id]["content"] if section_id else ""
            page_start = nodes[section_id]["page_start"] if section_id else None
            page_end = nodes[section_id]["page_end"] if section_id else None
            for state_name in state_names:
                title = f"{mechanism_title} {state_name}"
                state_id = ensure_sp90a_entity(
                    title,
                    "state_component",
                    content=section_content or title,
                    section_refs=[section_ref] if section_ref else [],
                    page_start=page_start,
                    page_end=page_end,
                )
                add_edge(edges, edge_seen, mechanism_node_id, "has_state_component", state_id, explicit=True)
                add_edge(edges, edge_seen, state_id, "part_of", internal_state_id, explicit=False, inference_level="low")

        section_entity_links = [
            ("7 Functional Model of a DRBG", "defines", "DRBG"),
            ("7 Functional Model of a DRBG", "has_mechanism", "DRBG Mechanism"),
            ("7.1 Entropy Input", "defines", "Entropy Input"),
            ("7.3 The Internal State", "defines", "Internal State"),
            ("7.3 The Internal State", "defines", "Working State"),
            ("7.4 The DRBG Mechanism Functions", "defines", "Instantiate Function"),
            ("7.4 The DRBG Mechanism Functions", "defines", "Reseed Function"),
            ("7.4 The DRBG Mechanism Functions", "defines", "Generate Function"),
            ("7.4 The DRBG Mechanism Functions", "defines", "Uninstantiate Function"),
            ("7.4 The DRBG Mechanism Functions", "defines", "Health Test Function"),
            ("8.5 DRBG Mechanism Boundaries", "defines", "DRBG Mechanism Boundary"),
            ("8.5 DRBG Mechanism Boundaries", "defines", "Distributed DRBG Mechanism Sub-Boundary"),
            ("8.5 DRBG Mechanism Boundaries", "defines", "Secure Channel"),
            ("8.6 Seeds", "defines", "Seed"),
            ("8.6.1 Seed Construction for Instantiation", "defines", "Seed Material"),
            ("8.6.5 Randomness Source", "defines", "Randomness Source"),
            ("8.6.7 Nonce", "defines", "Nonce"),
            ("8.7.1 Personalization String", "defines", "Personalization String"),
            ("8.7.2 Additional Input", "defines", "Additional Input"),
            ("8.8 Prediction Resistance and Backtracking Resistance", "defines", "Prediction Resistance"),
            ("8.8 Prediction Resistance and Backtracking Resistance", "defines", "Backtracking Resistance"),
            ("9.1 Instantiating a DRBG", "defines", "Instantiate Function"),
            ("9.2 Reseeding a DRBG Instantiation", "defines", "Reseed Function"),
            ("9.3.1 The Generate Function", "defines", "Generate Function"),
            ("9.4 Removing a DRBG Instantiation", "defines", "Uninstantiate Function"),
            ("10.1.1 Hash_DRBG", "defines", "Hash_DRBG"),
            ("10.1.2 HMAC_DRBG", "defines", "HMAC_DRBG"),
            ("10.1.2.2 The HMAC_DRBG Update Function (Update)", "defines", "HMAC_DRBG_Update"),
            ("10.2.1 CTR_DRBG", "defines", "CTR_DRBG"),
            ("10.2.1.2 The Update Function (CTR_DRBG_Update)", "defines", "CTR_DRBG_Update"),
            ("10.3.1 Derivation Function Using a Hash Function (Hash_df)", "defines", "Hash_df"),
            ("10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)", "defines", "Block_Cipher_df"),
            ("10.3.3 BCC and Block_Encrypt", "defines", "BCC"),
            ("10.3.3 BCC and Block_Encrypt", "defines", "Block_Encrypt"),
            ("11.1 Minimal Documentation Requirements", "defines", "Minimal Documentation Requirements"),
            ("11.2 Implementation Validation Testing", "defines", "Implementation Validation Testing"),
            ("11.3 Health Testing", "defines", "Health Testing"),
            ("11.3.1 Known Answer Testing", "defines", "Known Answer Testing"),
            ("11.3.2 Testing the Instantiate Function", "defines", "Instantiate Testing"),
            ("11.3.3 Testing the Generate Function", "defines", "Generate Testing"),
            ("11.3.4 Testing the Reseed Function", "defines", "Reseed Testing"),
            ("11.3.5 Testing the Uninstantiate Function", "defines", "Uninstantiate Testing"),
            ("11.4 Error Handling", "defines", "Error Handling"),
            ("11.4.2 Errors Encountered During Health Testing", "defines", "Catastrophic Error"),
            ("11.4.2 Errors Encountered During Health Testing", "defines", "Error State"),
        ]
        for section_title, rel, entity_title in section_entity_links:
            section_id = sp90a_lookup(section_title)
            entity_id = sp90a_lookup(entity_title)
            if section_id and entity_id:
                add_edge(edges, edge_seen, section_id, rel, entity_id, explicit=False, inference_level="low")
                add_edge(edges, edge_seen, entity_id, "described_in", section_id, explicit=False, inference_level="low")

        figure_summary_map = {
            1: ["DRBG", "DRBG Mechanism", "Randomness Source", "Entropy Input", "Nonce", "Personalization String", "Additional Input"],
            2: ["DRBG", "Seed", "Seed Material", "Instantiate Function"],
            3: ["DRBG Mechanism", "Internal State", "DRBG Mechanism Boundary", "Instantiate Function", "Generate Function", "Reseed Function", "Uninstantiate Function", "Health Test Function"],
            4: ["Distributed DRBG Mechanism Sub-Boundary", "Secure Channel", "Internal State"],
            5: ["Seed Material", "Entropy Input", "Nonce", "Personalization String"],
            6: ["Seed Material", "Entropy Input", "Additional Input", "Internal State"],
            7: ["Prediction Resistance", "Backtracking Resistance", "Internal State"],
            8: ["Hash_DRBG"],
            9: ["HMAC_DRBG", "Generate Function"],
            10: ["HMAC_DRBG_Update"],
            11: ["CTR_DRBG_Update"],
            12: ["CTR_DRBG"],
        }
        for number, titles in figure_summary_map.items():
            figure_id = sp90a_figure_ids.get(number)
            if not figure_id:
                continue
            if number == 1:
                add_edge(edges, edge_seen, sp90a_lookup("7 Functional Model of a DRBG"), "has_figure", figure_id, explicit=False, inference_level="low")
            elif number == 2:
                add_edge(edges, edge_seen, sp90a_lookup("8.2 DRBG Instantiations"), "has_figure", figure_id, explicit=False, inference_level="low")
            elif number in {3, 4}:
                add_edge(edges, edge_seen, sp90a_lookup("8.5 DRBG Mechanism Boundaries"), "has_figure", figure_id, explicit=False, inference_level="low")
            elif number in {5, 6}:
                add_edge(edges, edge_seen, sp90a_lookup("8.6 Seeds"), "has_figure", figure_id, explicit=False, inference_level="low")
            elif number == 7:
                add_edge(edges, edge_seen, sp90a_lookup("8.8 Prediction Resistance and Backtracking Resistance"), "has_figure", figure_id, explicit=False, inference_level="low")
            elif number == 8:
                add_edge(edges, edge_seen, sp90a_lookup("10.1.1 Hash_DRBG"), "has_figure", figure_id, explicit=False, inference_level="low")
            elif number in {9, 10}:
                add_edge(edges, edge_seen, sp90a_lookup("10.1.2 HMAC_DRBG"), "has_figure", figure_id, explicit=False, inference_level="low")
            elif number in {11, 12}:
                add_edge(edges, edge_seen, sp90a_lookup("10.2.1 CTR_DRBG"), "has_figure", figure_id, explicit=False, inference_level="low")
            for title in titles:
                entity_id = sp90a_lookup(title)
                if entity_id:
                    add_edge(edges, edge_seen, figure_id, "summarizes", entity_id, explicit=False, inference_level="low")

        table_summary_map = {
            1: ("8.4 Security Strengths Supported by an Instantiation", ["Security Strength"]),
            2: ("10.1 DRBG Mechanisms Based on Hash Functions", ["Hash_DRBG", "HMAC_DRBG"]),
            3: ("10.2.1 CTR_DRBG", ["CTR_DRBG"]),
        }
        for number, (section_title, titles) in table_summary_map.items():
            table_id = sp90a_table_ids.get(number)
            if not table_id:
                continue
            add_edge(edges, edge_seen, sp90a_lookup(section_title), "has_table", table_id, explicit=False, inference_level="low")
            for title in titles:
                entity_id = sp90a_lookup(title)
                if entity_id:
                    add_edge(edges, edge_seen, table_id, "summarizes", entity_id, explicit=False, inference_level="low")

        crosswalk_specs_pending.extend(
            [
                ("standard-sp-800-90a", "references", sp90a_doc_id, False, "low", "MEGA cites SP 800-90A; this node links the MEGA standard reference to the ingested SP 800-90A source document."),
                ("input-i-90a", "references", sp90a_doc_id, False, "low", "The MEGA I_90A input is explicitly the vendor questionnaire for SP 800-90A constructions."),
                ("class-ccn-drng", "related_to", drbg_id, False, "low", "MEGA CCN-DRNG evaluates DRBG constructions and explicitly references SP 800-90A mechanisms."),
                ("class-ccn-edrng", "related_to", drbg_id, False, "low", "MEGA CCN-EDRNG extends the DRNG context while still referencing SP 800-90A constructions."),
                ("concept-seed-material", "related_to", seed_id, False, "low", "MEGA seed material and SP 800-90A seed construction cover the same seeding context without asserting full equivalence."),
                ("concept-seed-material", "related_to", seed_material_id, False, "low", "Both documents discuss seed material explicitly as the basis for instantiation and reseeding."),
                ("concept-additional-input", "maps_to", additional_input_id, False, "low", "MEGA additional input is explicitly aligned with the SP 800-90A additional input notion in the DRNG context."),
                ("property-forward-secrecy", "related_to", prediction_resistance_id, False, "low", "MEGA forward secrecy and SP 800-90A prediction resistance both concern limiting knowledge of future outputs, but the definitions are not stated as identical."),
                ("property-backward-secrecy", "related_to", backtracking_resistance_id, False, "low", "MEGA backward secrecy and SP 800-90A backtracking resistance both concern limiting knowledge of prior outputs, but the definitions are not stated as identical."),
                ("component-post-processing-component", "related_to", mechanism_id, False, "low", "MEGA post-processing may be implemented by a DRBG mechanism, especially in HPTRNG and NPTRNG designs, without implying universal equivalence."),
                ("function-state-transition-function", "related_to", generate_function_id, False, "low", "MEGA state transition function is exercised inside SP 800-90A generate and reseed processing, but the documents use different abstractions."),
                ("function-output-function", "related_to", generate_function_id, False, "low", "MEGA output function corresponds to the output-producing portion of the SP 800-90A generate function without being defined as the same entity."),
                ("task-ccn-drng-algorithmic", "maps_to", sp90a_doc_id, False, "low", "MEGA DRNG algorithmic evaluation explicitly includes an SP 800-90A compliance review for approved constructions."),
                ("task-ccn-edrng-algorithmic", "maps_to", sp90a_doc_id, False, "low", "MEGA EDRNG algorithmic evaluation explicitly includes an SP 800-90A compliance review for approved constructions."),
                (randomness_source_id, "maps_to", lookup("Entropy Source", "SP 800-90B"), False, "low", "SP 800-90A randomness source is supplied by an entropy source or RBG and, in the approved entropy-source case, maps to the SP 800-90B entropy-source side of the architecture."),
                (entropy_input_id, "depends_on", sp90b_entropy_output_id, False, "low", "SP 800-90A entropy input is taken from the output of the randomness source; when that source is an SP 800-90B entropy source, this corresponds to the entropy-source output."),
                (fresh_entropy_id, "related_to", sp90b_entropy_output_id, False, "low", "SP 800-90A fresh entropy is provided by an entropy source or live entropy source, which is related to SP 800-90B entropy-source output."),
                (hash_df_id, "related_to", lookup("Vetted Conditioning Component", "SP 800-90B"), False, "low", "Hash_df is one of the conditioning constructions aligned with the vetted-conditioning discussion in SP 800-90B."),
                (block_cipher_df_id, "related_to", lookup("Vetted Conditioning Component", "SP 800-90B"), False, "low", "Block_Cipher_df is one of the conditioning constructions aligned with the vetted-conditioning discussion in SP 800-90B."),
                (health_testing_id, "is_distinct_from", lookup("Health Tests", "SP 800-90B"), False, "low", "SP 800-90A health testing concerns DRBG assurance and self-tests, whereas SP 800-90B health tests concern entropy-source and noise-source behavior."),
            ]
        )

    evidence_nodes = []
    for node in list(nodes.values()):
        if node["type"] == "evidence_chunk":
            continue
        snippet = node["content"] or node["title"]
        snippet = snippet.strip()[:2000]
        page_start = node["page_start"] or 1
        page_end = node["page_end"] or page_start
        ev_id = f"evidence-{slugify(node['id'])}"
        tag = source_tag(node["source_document"])
        if node["source_document"] == "MEGA":
            evidence_title = f"EV_p{page_start:03d}_{slugify(node['title'], sep='_')}_001"
        else:
            evidence_title = f"EV_{tag}_p{page_start:03d}_{slugify(node['title'], sep='_')}_001"
        evidence_node = add_node(
            ev_id,
            evidence_title,
            "evidence_chunk",
            source_document=node["source_document"],
            source_file=node["source_file"],
            page_start=page_start,
            page_end=page_end,
            section_refs=node["section_refs"],
            content=snippet,
            aliases=[],
            extraction_confidence="high" if not node["needs_review"] else "medium",
            referenced_entities=[node["id"]],
            tags=[tag, "evidence_chunk"],
        )
        node["evidence_ids"] = [ev_id]
        evidence_nodes.append(evidence_node)
        add_edge(edges, edge_seen, node["id"], "evidenced_by", ev_id, explicit=True, page_start=page_start, page_end=page_end)
        add_edge(edges, edge_seen, ev_id, "references", node["id"], explicit=False, inference_level="low", page_start=page_start, page_end=page_end)
        if node["source_document"] == "MEGA":
            source_document_id = lookup("mega.pdf", "MEGA")
        elif node["source_document"] == "SP 800-90B":
            source_document_id = sp_doc_id
        elif node["source_document"] == "SP 800-90A Rev. 1":
            source_document_id = sp90a_doc_id
        else:
            source_document_id = None
        add_edge(edges, edge_seen, source_document_id, "includes", ev_id, explicit=False, inference_level="low", page_start=page_start, page_end=page_end)
        evidence_section_id = lookup(deepest_section(node["section_refs"]) or "", node["source_document"])
        if evidence_section_id:
            add_edge(edges, edge_seen, evidence_section_id, "includes", ev_id, explicit=False, inference_level="low", page_start=page_start, page_end=page_end)

    if sp_doc_id:
        crosswalk_specs_pending.extend(
            [
                ("component-health-tests", "maps_to", lookup("Health Tests", "SP 800-90B"), False, "low", "Both documents define a health-testing component in the entropy/RNG architecture."),
                ("concept-start-up-test", "maps_to", lookup("Start-up testing", "SP 800-90B"), False, "low", "MEGA Start-Up Test is aligned with SP 800-90B start-up testing, but the procedures are not identical."),
                ("concept-online-test", "partially_equivalent_to", lookup("Continuous test", "SP 800-90B"), False, "low", "MEGA Online Test and SP 800-90B continuous tests both monitor runtime degradation, but they are not defined as identical procedures."),
                ("concept-total-failure-test", "related_to", lookup("Repetition Count Test", "SP 800-90B"), False, "low", "SP 800-90B Repetition Count Test addresses catastrophic failures, which is related to MEGA's Total Failure Test without establishing exact equivalence."),
                ("concept-raw-random-numbers", "partially_equivalent_to", lookup("Raw data", "SP 800-90B"), False, "low", "MEGA raw random numbers correspond to the digitized noise-source output that SP 800-90B calls raw data, but the documents keep different contextual stage terminology."),
                ("component-post-processing-component", "partially_equivalent_to", lookup("Conditioning Component", "SP 800-90B"), False, "low", "Both documents describe a deterministic component that processes noise-source output, but MEGA post-processing and SP 800-90B conditioning are not stated as universally identical."),
                ("test-ccn-ptrng-blackbox-90b", "maps_to", lookup("6.2 Non-IID Track: Entropy Estimation for Non-IID Data", "SP 800-90B"), False, "low", "MEGA PTRNG 90B black-box testing explicitly invokes SP 800-90B entropy estimators from Section 6.2."),
                ("test-ccn-ptrng-blackbox-90b", "maps_to", lookup("3.1.4 Restart Tests", "SP 800-90B"), False, "low", "MEGA PTRNG 90B black-box testing explicitly invokes SP 800-90B restart tests from Section 3.1.4."),
                ("test-ccn-nptrng-blackbox-90b", "maps_to", lookup("6.2 Non-IID Track: Entropy Estimation for Non-IID Data", "SP 800-90B"), False, "low", "MEGA NPTRNG 90B black-box testing explicitly invokes SP 800-90B entropy estimators from Section 6.2."),
                ("test-ccn-nptrng-blackbox-90b", "maps_to", lookup("3.1.4 Restart Tests", "SP 800-90B"), False, "low", "MEGA NPTRNG 90B black-box testing explicitly invokes SP 800-90B restart tests from Section 3.1.4."),
                ("task-ccn-ptrng-blackbox", "inspired_by", lookup("3.1 Validation Process", "SP 800-90B"), False, "low", "MEGA black-box validation borrows SP 800-90B validation procedures for entropy estimation and restart testing."),
                ("task-ccn-nptrng-blackbox", "inspired_by", lookup("3.1 Validation Process", "SP 800-90B"), False, "low", "MEGA black-box validation borrows SP 800-90B validation procedures for entropy estimation and restart testing."),
            ]
        )

    uncertain_mappings = []
    for source_id, rel, target_id, explicit, inference_level, notes_text in crosswalk_specs_pending:
        if source_id not in nodes or not target_id or target_id not in nodes:
            continue
        evidence_ids = nodes[source_id].get("evidence_ids", [])[:1] + nodes[target_id].get("evidence_ids", [])[:1]
        add_edge(
            edges,
            edge_seen,
            source_id,
            rel,
            target_id,
            explicit=explicit,
            inference_level=inference_level,
            evidence_ids=evidence_ids,
            notes=notes_text,
        )
        if not explicit:
            uncertain_mappings.append(
                {
                    "source": nodes[source_id]["title"],
                    "relation": rel,
                    "target": nodes[target_id]["title"],
                    "source_document": nodes[source_id]["source_document"],
                    "target_document": nodes[target_id]["source_document"],
                    "notes": notes_text,
                }
            )

    intermediate_dir = root / "data" / "intermediate"
    evidence_dir = root / "data" / "evidence"
    chunks_dir = root / "data" / "chunks"
    graph_dir = root / "graph"
    intermediate_dir.mkdir(parents=True, exist_ok=True)
    evidence_dir.mkdir(parents=True, exist_ok=True)
    chunks_dir.mkdir(parents=True, exist_ok=True)
    graph_dir.mkdir(parents=True, exist_ok=True)

    parsed = {
        "mega": {
            "sections": sections,
            "glossary": glossary,
            "inputs": inputs,
            "tasks": tasks,
            "tests": tests,
            "requirements": requirements,
            "notes": notes,
            "tables": tables,
            "figures": figures,
            "references": references,
        },
        "sp80090b": sp_parsed,
        "sp80090a": sp90a_parsed,
    }
    (intermediate_dir / "parsed_entities.json").write_text(json.dumps(parsed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (evidence_dir / "evidence_chunks.json").write_text(json.dumps([node for node in nodes.values() if node["type"] == "evidence_chunk"], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (chunks_dir / "chunks.json").write_text(json.dumps([{"id": node["id"], "title": node["title"], "content": node["content"]} for node in nodes.values() if node["type"] == "evidence_chunk"], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    node_rows = sorted(nodes.values(), key=lambda item: item["id"])
    edge_rows = sorted(edges, key=lambda item: item["id"])
    node_by_id = {node["id"]: node for node in node_rows}

    (graph_dir / "nodes.json").write_text(json.dumps(node_rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (graph_dir / "edges.json").write_text(json.dumps(edge_rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    node_fields = [
        "id",
        "title",
        "type",
        "source_document",
        "source_file",
        "identifier",
        "owner_class",
        "page_start",
        "page_end",
        "status",
        "needs_review",
        "explicit_relations_verified",
        "section_refs",
        "aliases",
        "requirement_ids",
        "task_ids",
        "test_ids",
        "note_ids",
        "evidence_ids",
        "extraction_confidence",
        "referenced_entities",
        "content",
    ]
    edge_fields = [
        "id",
        "source",
        "type",
        "target",
        "explicit",
        "inference_level",
        "page_start",
        "page_end",
        "section_refs",
        "evidence_ids",
        "notes",
    ]
    write_csv(graph_dir / "nodes.csv", node_rows, node_fields)
    write_csv(graph_dir / "edges.csv", edge_rows, edge_fields)

    ontology_lines = [
        "# Ontology",
        "",
        "## Node Types",
        *[f"- `{item}`" for item in ALL_NODE_TYPES],
    ]
    relation_lines = [
        "# Relation Types",
        "",
        *[f"- `{item}`" for item in ALL_RELATION_TYPES],
    ]
    (graph_dir / "ontology.md").write_text("\n".join(ontology_lines) + "\n", encoding="utf-8")
    (graph_dir / "relation_types.md").write_text("\n".join(relation_lines) + "\n", encoding="utf-8")

    sp_node_count = len([node for node in node_rows if node["source_document"] == "SP 800-90B"])
    sp_edge_count = len(
        [
            edge
            for edge in edge_rows
            if node_by_id[edge["source"]]["source_document"] == "SP 800-90B"
            or node_by_id[edge["target"]]["source_document"] == "SP 800-90B"
        ]
    )
    sp90a_node_count = len([node for node in node_rows if node["source_document"] == "SP 800-90A Rev. 1"])
    sp90a_edge_count = len(
        [
            edge
            for edge in edge_rows
            if node_by_id[edge["source"]]["source_document"] == "SP 800-90A Rev. 1"
            or node_by_id[edge["target"]]["source_document"] == "SP 800-90A Rev. 1"
        ]
    )
    mapping_relation_types = {"maps_to", "inspired_by", "partially_equivalent_to", "related_to", "references"}
    cross_document_edges = [
        edge
        for edge in edge_rows
        if node_by_id[edge["source"]]["source_document"] != node_by_id[edge["target"]]["source_document"]
    ]
    cross_document_mappings = [edge for edge in cross_document_edges if edge["type"] in mapping_relation_types]
    mega_only_node_count = len([node for node in node_rows if node["source_document"] == "MEGA"])
    mega_only_edge_count = len(
        [
            edge
            for edge in edge_rows
            if node_by_id[edge["source"]]["source_document"] == "MEGA"
            and node_by_id[edge["target"]]["source_document"] == "MEGA"
        ]
    )
    graph_without_sp90a_node_count = len([node for node in node_rows if node["source_document"] != "SP 800-90A Rev. 1"])
    graph_without_sp90a_edge_count = len(
        [
            edge
            for edge in edge_rows
            if node_by_id[edge["source"]]["source_document"] != "SP 800-90A Rev. 1"
            and node_by_id[edge["target"]]["source_document"] != "SP 800-90A Rev. 1"
        ]
    )
    sp90a_to_sp90b_mappings = [
        edge
        for edge in cross_document_mappings
        if {node_by_id[edge["source"]]["source_document"], node_by_id[edge["target"]]["source_document"]}
        == {"SP 800-90A Rev. 1", "SP 800-90B"}
    ]
    mega_to_sp90a_mappings = [
        edge
        for edge in cross_document_mappings
        if {node_by_id[edge["source"]]["source_document"], node_by_id[edge["target"]]["source_document"]}
        == {"MEGA", "SP 800-90A Rev. 1"}
    ]
    sp90a_uncertain_mappings = [
        item
        for item in uncertain_mappings
        if "SP 800-90A Rev. 1" in {item["source_document"], item["target_document"]}
    ]
    intentionally_distinct_nodes = [
        "SP 800-90A::Health Testing vs SP 800-90B::Health Tests",
        "SP 800-90A::Randomness Source vs SP 800-90B::Entropy Source",
        "SP 800-90A::Entropy Input vs SP 800-90B::Entropy Source Output",
        "MEGA::Forward Secrecy vs SP 800-90A::Prediction Resistance",
        "MEGA::Backward Secrecy vs SP 800-90A::Backtracking Resistance",
        "MEGA::Additional Input vs SP 800-90A::Additional Input",
    ]
    sp90a_open_questions = [
        "Whether MEGA forward secrecy should be treated as stronger than or only adjacent to SP 800-90A prediction resistance remains intentionally unresolved.",
        "Whether MEGA backward secrecy should be treated as stronger than or only adjacent to SP 800-90A backtracking resistance remains intentionally unresolved.",
        "The MEGA output-function abstraction does not map one-to-one onto a single named SP 800-90A function and is left conservative in the crosswalk.",
        "The MEGA post-processing component can be instantiated by a DRBG mechanism, but the documents do not justify a global equivalence claim.",
    ]
    combined_open_questions = open_questions + sp90a_open_questions

    summary = {
        "node_count": len(node_rows),
        "edge_count": len(edge_rows),
        "requirement_count": len([node for node in node_rows if node["type"] == "requirement"]),
        "task_count": len([node for node in node_rows if node["type"] == "evaluation_task"]),
        "test_count": len([node for node in node_rows if node["type"] == "evaluation_test"]),
        "note_count": len([node for node in node_rows if node["type"] == "note"]),
        "sp80090b_new_node_count": sp_node_count,
        "sp80090b_new_edge_count": sp_edge_count,
        "sp80090a_new_node_count": sp90a_node_count,
        "sp80090a_new_edge_count": sp90a_edge_count,
        "sp80090a_to_sp80090b_mapping_count": len(sp90a_to_sp90b_mappings),
        "mega_to_sp80090a_mapping_count": len(mega_to_sp90a_mappings),
        "sp80090a_uncertain_mapping_count": len(sp90a_uncertain_mappings),
        "intentionally_distinct_nodes": intentionally_distinct_nodes,
        "cross_document_mapping_count": len(cross_document_mappings),
        "uncertain_mappings": uncertain_mappings,
        "open_questions": combined_open_questions,
    }
    (intermediate_dir / "build_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (intermediate_dir / "open_questions.json").write_text(json.dumps(combined_open_questions, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    integration_lines = [
        "# SP 800-90B Integration Report",
        "",
        f"- MEGA-only baseline nodes / edges: `{mega_only_node_count}` / `{mega_only_edge_count}`",
        f"- Final graph nodes / edges: `{len(node_rows)}` / `{len(edge_rows)}`",
        f"- New SP 800-90B nodes: `{sp_node_count}`",
        f"- New edges touching SP 800-90B nodes: `{sp_edge_count}`",
        f"- Cross-document mappings: `{len(cross_document_mappings)}`",
        "",
        "## Mapping Edges",
    ]
    if cross_document_mappings:
        for edge in cross_document_mappings:
            integration_lines.append(
                f"- `{node_by_id[edge['source']]['title']}` -> `{edge['type']}` -> `{node_by_id[edge['target']]['title']}`"
            )
    else:
        integration_lines.append("- None.")
    integration_lines.extend(["", "## Uncertain Mappings Requiring Review"])
    if uncertain_mappings:
        for item in uncertain_mappings:
            integration_lines.append(
                f"- `{item['source']}` -> `{item['relation']}` -> `{item['target']}`: {item['notes']}"
            )
    else:
        integration_lines.append("- None.")
    (intermediate_dir / "sp80090b_integration_report.md").write_text(
        "\n".join(integration_lines) + "\n",
        encoding="utf-8",
    )

    sp90a_integration_lines = [
        "# SP 800-90A Integration Report",
        "",
        f"- Baseline graph without SP 800-90A nodes / edges: `{graph_without_sp90a_node_count}` / `{graph_without_sp90a_edge_count}`",
        f"- Final graph nodes / edges: `{len(node_rows)}` / `{len(edge_rows)}`",
        f"- New SP 800-90A nodes: `{sp90a_node_count}`",
        f"- New edges touching SP 800-90A nodes: `{sp90a_edge_count}`",
        f"- SP 800-90A ↔ SP 800-90B mappings: `{len(sp90a_to_sp90b_mappings)}`",
        f"- MEGA ↔ SP 800-90A mappings: `{len(mega_to_sp90a_mappings)}`",
        f"- Unresolved ambiguities: `{len(sp90a_open_questions)}`",
        "",
        "## Intentionally Distinct Nodes",
        *[f"- {item}" for item in intentionally_distinct_nodes],
        "",
        "## Uncertain Mappings Requiring Review",
        *([f"- `{item['source']}` -> `{item['relation']}` -> `{item['target']}`: {item['notes']}" for item in sp90a_uncertain_mappings] or ["- None."]),
    ]
    (intermediate_dir / "sp80090a_integration_report.md").write_text(
        "\n".join(sp90a_integration_lines) + "\n",
        encoding="utf-8",
    )

    crosswalk_lines = [
        "# SP 800-90A Crosswalk Report",
        "",
        f"- SP 800-90A ↔ SP 800-90B mappings: `{len(sp90a_to_sp90b_mappings)}`",
        f"- MEGA ↔ SP 800-90A mappings: `{len(mega_to_sp90a_mappings)}`",
        f"- Uncertain mappings requiring review: `{len(sp90a_uncertain_mappings)}`",
        "",
        "## SP 800-90A ↔ SP 800-90B Mappings",
        *([f"- `{node_by_id[edge['source']]['title']}` -> `{edge['type']}` -> `{node_by_id[edge['target']]['title']}`" for edge in sp90a_to_sp90b_mappings] or ["- None."]),
        "",
        "## MEGA ↔ SP 800-90A Mappings",
        *([f"- `{node_by_id[edge['source']]['title']}` -> `{edge['type']}` -> `{node_by_id[edge['target']]['title']}`" for edge in mega_to_sp90a_mappings] or ["- None."]),
        "",
        "## Distinctions Preserved",
        *[f"- {item}" for item in intentionally_distinct_nodes],
        "",
        "## Open Questions",
        *[f"- {item}" for item in sp90a_open_questions],
    ]
    (intermediate_dir / "sp80090a_crosswalk_report.md").write_text(
        "\n".join(crosswalk_lines) + "\n",
        encoding="utf-8",
    )

    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
