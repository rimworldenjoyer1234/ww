#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


DOCUMENTS = [
    {
        "key": "mega",
        "source_document": "MEGA",
        "source_file": "mega.pdf",
    },
    {
        "key": "sp80090b",
        "source_document": "SP 800-90B",
        "source_file": "NIST.SP.800-90B.pdf",
    },
    {
        "key": "sp80090a",
        "source_document": "SP 800-90A Rev. 1",
        "source_file": "NIST.SP.800-90Ar1.pdf",
    },
]


def extract_layout_pages(root: Path, pdf_path: Path, out_dir: Path) -> dict:
    layout_breaks_path = out_dir / "layout_text_with_breaks.txt"
    subprocess.run(
        ["pdftotext", "-layout", "-enc", "UTF-8", str(pdf_path), str(layout_breaks_path)],
        check=True,
    )

    raw_text = layout_breaks_path.read_text(encoding="utf-8")
    pages = [page for page in raw_text.split("\f") if page.strip()]

    page_index = []
    for page_number, page_text in enumerate(pages, start=1):
        page_path = out_dir / f"page_{page_number:03d}.txt"
        page_path.write_text(page_text.rstrip() + "\n", encoding="utf-8")
        page_index.append(
            {
                "page": page_number,
                "path": str(page_path.relative_to(root)),
                "chars": len(page_text),
                "lines": len(page_text.splitlines()),
            }
        )

    (out_dir / "layout_text.txt").write_text("\n".join(pages) + "\n", encoding="utf-8")
    pages_json_path = out_dir / "pages.json"
    pages_json_path.write_text(
        json.dumps({"page_count": len(pages), "pages": page_index}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return {
        "page_count": len(pages),
        "pages_path": str(pages_json_path.relative_to(root)),
        "layout_text_with_breaks": str(layout_breaks_path.relative_to(root)),
        "layout_text": str((out_dir / "layout_text.txt").relative_to(root)),
    }


def extract_plain_text(root: Path, pdf_path: Path, out_dir: Path) -> dict:
    plain_breaks_path = out_dir / "plain_text_with_breaks.txt"
    subprocess.run(
        ["pdftotext", "-enc", "UTF-8", str(pdf_path), str(plain_breaks_path)],
        check=True,
    )
    raw_text = plain_breaks_path.read_text(encoding="utf-8")
    pages = [page for page in raw_text.split("\f") if page.strip()]
    (out_dir / "plain_text.txt").write_text("\n".join(pages) + "\n", encoding="utf-8")
    return {
        "plain_text_with_breaks": str(plain_breaks_path.relative_to(root)),
        "plain_text": str((out_dir / "plain_text.txt").relative_to(root)),
    }


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    extracted_root = root / "data" / "extracted_text"
    extracted_root.mkdir(parents=True, exist_ok=True)

    manifest = {"documents": []}
    for doc in DOCUMENTS:
        pdf_path = root / doc["source_file"]
        if not pdf_path.exists():
            raise FileNotFoundError(f"Missing source PDF: {pdf_path}")

        out_dir = extracted_root / doc["key"]
        out_dir.mkdir(parents=True, exist_ok=True)

        layout_meta = extract_layout_pages(root, pdf_path, out_dir)
        plain_meta = extract_plain_text(root, pdf_path, out_dir)

        document_meta = {
            "key": doc["key"],
            "source_document": doc["source_document"],
            "source_file": doc["source_file"],
            "base_dir": str(out_dir.relative_to(root)),
            **layout_meta,
            **plain_meta,
        }
        (out_dir / "manifest.json").write_text(
            json.dumps(document_meta, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        manifest["documents"].append(document_meta)

    (extracted_root / "documents.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(
        json.dumps(
            {
                "documents": [
                    {
                        "key": item["key"],
                        "source_file": item["source_file"],
                        "page_count": item["page_count"],
                    }
                    for item in manifest["documents"]
                ]
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
