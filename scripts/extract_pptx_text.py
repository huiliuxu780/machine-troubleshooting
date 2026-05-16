#!/usr/bin/env python3
import argparse
import json
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

NS_A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def natural_key(path: str):
    return [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", path)]


def extract_slide_text(pptx_path: Path):
    slides = []
    with zipfile.ZipFile(pptx_path) as archive:
        names = sorted(
            (name for name in archive.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", name)),
            key=natural_key,
        )
        for index, name in enumerate(names, start=1):
            root = ET.fromstring(archive.read(name))
            texts = []
            for node in root.iter(f"{NS_A}t"):
                if node.text and node.text.strip():
                    texts.append(node.text.strip())
            slides.append({"slide": index, "text": texts})
    return slides


def write_markdown(pptx_path: Path, slides, raw_root: Path, out_dir: Path):
    rel = pptx_path.relative_to(raw_root)
    safe_name = re.sub(r"[^0-9A-Za-z\u4e00-\u9fff._-]+", "_", str(rel.with_suffix("")))
    out_path = out_dir / f"{safe_name}.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        f"# {rel}",
        "",
        f"- Source path: `{pptx_path}`",
        f"- Slides: {len(slides)}",
        "",
    ]
    for slide in slides:
        lines.append(f"## Slide {slide['slide']}")
        if slide["text"]:
            for item in slide["text"]:
                lines.append(f"- {item}")
        else:
            lines.append("- [no text extracted]")
        lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")
    return out_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("raw_root", type=Path)
    parser.add_argument("out_dir", type=Path)
    args = parser.parse_args()

    raw_root = args.raw_root.resolve()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    inventory = []
    for pptx_path in sorted(raw_root.rglob("*.pptx")):
        slides = extract_slide_text(pptx_path)
        text_items = sum(len(slide["text"]) for slide in slides)
        out_path = write_markdown(pptx_path, slides, raw_root, out_dir)
        inventory.append(
            {
                "source_path": str(pptx_path),
                "relative_path": str(pptx_path.relative_to(raw_root)),
                "slides": len(slides),
                "text_items": text_items,
                "extracted_text": str(out_path),
            }
        )

    (out_dir / "pptx-inventory.json").write_text(
        json.dumps(inventory, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    lines = ["# PPTX Inventory", ""]
    lines.append("| # | Source | Slides | Text Items | Extracted Text |")
    lines.append("| --- | --- | ---: | ---: | --- |")
    for index, item in enumerate(inventory, start=1):
        lines.append(
            f"| {index} | `{item['relative_path']}` | {item['slides']} | {item['text_items']} | `{Path(item['extracted_text']).relative_to(out_dir)}` |"
        )
    lines.append("")
    (out_dir / "pptx-inventory.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"extracted {len(inventory)} pptx files")


if __name__ == "__main__":
    main()
