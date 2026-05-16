#!/usr/bin/env python3
import html
import json
import re
import zlib
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
RAW_ROOT = ROOT / "source-ppts" / "raw"
OUT_DIR = ROOT / "source-ppts" / "extracted-references"

NS_MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
NS_REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"
NS_DOC_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def safe_name(path: Path) -> str:
    rel = path.relative_to(RAW_ROOT).with_suffix("")
    return re.sub(r"[^0-9A-Za-z\u4e00-\u9fff._-]+", "_", str(rel))


def decode_pdf_literal(value: bytes) -> str:
    value = value[1:-1]
    value = re.sub(rb"\\([nrtbf()\\])", lambda m: {
        b"n": b"\n",
        b"r": b"\r",
        b"t": b"\t",
        b"b": b"\b",
        b"f": b"\f",
        b"(": b"(",
        b")": b")",
        b"\\": b"\\",
    }.get(m.group(1), m.group(1)), value)
    for encoding in ("utf-16-be", "utf-8", "latin1"):
        try:
            text = value.decode(encoding)
            if text.strip():
                return text
        except UnicodeDecodeError:
            pass
    return ""


def decode_pdf_hex(value: bytes) -> str:
    hex_text = re.sub(rb"\s+", b"", value[1:-1])
    if len(hex_text) % 2:
        hex_text += b"0"
    try:
        raw = bytes.fromhex(hex_text.decode("ascii"))
    except ValueError:
        return ""
    for encoding in ("utf-16-be", "utf-8", "latin1"):
        try:
            text = raw.decode(encoding)
            if text.strip():
                return text
        except UnicodeDecodeError:
            pass
    return ""


def extract_pdf_text(path: Path) -> tuple[str, list[str]]:
    data = path.read_bytes()
    chunks = [data]
    for match in re.finditer(rb"<<(?P<dict>.*?)>>\s*stream\r?\n(?P<body>.*?)\r?\nendstream", data, re.S):
        dictionary = match.group("dict")
        body = match.group("body").strip(b"\r\n")
        if b"FlateDecode" in dictionary:
            try:
                chunks.append(zlib.decompress(body))
            except zlib.error:
                chunks.append(body)
        else:
            chunks.append(body)

    texts: list[str] = []
    for chunk in chunks:
        for literal in re.findall(rb"\((?:\\.|[^\\()]){2,300}\)", chunk):
            text = decode_pdf_literal(literal)
            if text:
                texts.append(text)
        for hex_value in re.findall(rb"<[0-9A-Fa-f\s]{4,400}>", chunk):
            text = decode_pdf_hex(hex_value)
            if text:
                texts.append(text)

    cleaned: list[str] = []
    seen = set()
    for text in texts:
        text = re.sub(r"\s+", " ", text).strip()
        text = text.strip("\x00")
        if len(text) < 2:
            continue
        if text in seen:
            continue
        if sum(ch.isprintable() for ch in text) / max(len(text), 1) < 0.75:
            continue
        seen.add(text)
        cleaned.append(text)
        if len(cleaned) >= 500:
            break
    status = "parsed_basic_pdf_text" if cleaned else "metadata_only_no_text_extracted"
    return status, cleaned


def cell_text(cell: ET.Element, shared_strings: list[str]) -> str:
    cell_type = cell.attrib.get("t")
    if cell_type == "s":
        value = cell.find(f"{NS_MAIN}v")
        if value is not None and value.text and value.text.isdigit():
            index = int(value.text)
            return shared_strings[index] if index < len(shared_strings) else ""
    if cell_type == "inlineStr":
        return "".join(node.text or "" for node in cell.iter(f"{NS_MAIN}t")).strip()
    value = cell.find(f"{NS_MAIN}v")
    return value.text.strip() if value is not None and value.text else ""


def extract_xlsx(path: Path) -> tuple[str, list[dict]]:
    sheets: list[dict] = []
    with zipfile.ZipFile(path) as archive:
        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in archive.namelist():
            root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            for si in root.findall(f"{NS_MAIN}si"):
                shared_strings.append("".join(node.text or "" for node in si.iter(f"{NS_MAIN}t")).strip())

        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        rels = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        rel_map = {
            rel.attrib["Id"]: rel.attrib["Target"]
            for rel in rels.findall(f"{NS_REL}Relationship")
            if rel.attrib.get("Type") == f"{NS_DOC_REL}/worksheet"
        }

        for sheet in workbook.findall(f"{NS_MAIN}sheets/{NS_MAIN}sheet"):
            name = sheet.attrib.get("name", "Sheet")
            rel_id = sheet.attrib.get(f"{{http://schemas.openxmlformats.org/officeDocument/2006/relationships}}id")
            target = rel_map.get(rel_id or "")
            if not target:
                continue
            sheet_path = f"xl/{target}" if not target.startswith("/") else target.lstrip("/")
            if sheet_path not in archive.namelist():
                sheet_path = "xl/worksheets/" + Path(target).name
            root = ET.fromstring(archive.read(sheet_path))
            rows = []
            for row in root.findall(f"{NS_MAIN}sheetData/{NS_MAIN}row"):
                values = [cell_text(cell, shared_strings) for cell in row.findall(f"{NS_MAIN}c")]
                values = [value for value in values if value != ""]
                if values:
                    rows.append(values)
            sheets.append({"name": name, "rows": rows})
    return "parsed_xlsx_xml", sheets


def write_pdf_markdown(path: Path, status: str, lines: list[str], out_path: Path):
    body = [
        f"# {path.name}",
        "",
        f"- Source path: `{path}`",
        f"- File type: `{path.suffix.lower().lstrip('.')}`",
        f"- Parse status: `{status}`",
        "",
        "## Extracted Text",
        "",
    ]
    if lines:
        body.extend(f"- {line}" for line in lines)
    else:
        body.append("- No readable text extracted with the stdlib PDF extractor.")
    out_path.write_text("\n".join(body) + "\n", encoding="utf-8")


def write_xlsx_markdown(path: Path, status: str, sheets: list[dict], out_path: Path):
    body = [
        f"# {path.name}",
        "",
        f"- Source path: `{path}`",
        f"- File type: `xlsx`",
        f"- Parse status: `{status}`",
        "",
    ]
    for sheet in sheets:
        body.append(f"## Sheet: {sheet['name']}")
        body.append("")
        rows = sheet["rows"]
        if not rows:
            body.append("- [empty]")
            body.append("")
            continue
        max_cols = min(max(len(row) for row in rows), 8)
        body.append("| " + " | ".join(f"Col {index}" for index in range(1, max_cols + 1)) + " |")
        body.append("| " + " | ".join("---" for _ in range(max_cols)) + " |")
        for row in rows[:300]:
            cells = [html.escape(value) for value in row[:max_cols]]
            cells.extend([""] * (max_cols - len(cells)))
            body.append("| " + " | ".join(cells) + " |")
        if len(rows) > 300:
            body.append("")
            body.append(f"- Truncated after 300 of {len(rows)} non-empty rows.")
        body.append("")
    out_path.write_text("\n".join(body), encoding="utf-8")


def write_metadata_markdown(path: Path, status: str, out_path: Path):
    body = [
        f"# {path.name}",
        "",
        f"- Source path: `{path}`",
        f"- File type: `{path.suffix.lower().lstrip('.')}`",
        f"- Parse status: `{status}`",
        f"- File size bytes: {path.stat().st_size}",
        "",
        "No text parser is available for this file type in the current local environment.",
        "",
    ]
    out_path.write_text("\n".join(body), encoding="utf-8")


def main():
    if not RAW_ROOT.exists():
        raise SystemExit(
            "source-ppts/raw is not present. This repository intentionally excludes original source files; "
            "skip reference extraction unless you have restored the raw source archive locally."
        )
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    inventory = []
    for path in sorted(p for p in RAW_ROOT.rglob("*") if p.is_file() and p.suffix.lower() != ".pptx"):
        out_path = OUT_DIR / f"{safe_name(path)}.md"
        suffix = path.suffix.lower()
        if suffix == ".xlsx":
            status, sheets = extract_xlsx(path)
            write_xlsx_markdown(path, status, sheets, out_path)
            summary = f"{sum(len(sheet['rows']) for sheet in sheets)} non-empty rows across {len(sheets)} sheets"
        elif suffix == ".pdf":
            status, lines = extract_pdf_text(path)
            write_pdf_markdown(path, status, lines, out_path)
            summary = f"{len(lines)} text lines"
        else:
            status = "metadata_only"
            write_metadata_markdown(path, status, out_path)
            summary = f"{path.stat().st_size} bytes"
        inventory.append(
            {
                "source_path": str(path),
                "relative_path": str(path.relative_to(ROOT)),
                "file_type": suffix.lstrip("."),
                "parse_status": status,
                "extracted_text": str(out_path.relative_to(ROOT)),
                "summary": summary,
            }
        )

    (OUT_DIR / "reference-inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# Reference File Inventory", "", "| # | Source | Type | Parse Status | Extracted Text | Summary |", "| --- | --- | --- | --- | --- | --- |"]
    for index, item in enumerate(inventory, start=1):
        lines.append(
            f"| {index} | `{item['relative_path']}` | `{item['file_type']}` | `{item['parse_status']}` | `{item['extracted_text']}` | {item['summary']} |"
        )
    lines.append("")
    (OUT_DIR / "reference-inventory.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"extracted {len(inventory)} reference files")


if __name__ == "__main__":
    main()
