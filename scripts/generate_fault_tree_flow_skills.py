#!/usr/bin/env python3
import json
import re
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = ROOT / "machine-troubleshooting-skills"
OUT_ROOT = ROOT / "fault-tree-flow-skills"
CODEX_SKILL = ROOT / "codex-skills" / "fault-tree-flow-map" / "SKILL.md"


TALK_TRACK_MARKERS = [
    "Talk Tracks",
    "User Information To Collect",
    "Operating Rules",
    "一次只问一个排障问题",
    "不得编造源 PPT",
]


def clean(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        value = value[1:-1]
    return value.strip()


def parse_scalar(value: str):
    value = clean(value)
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False
    if value.lower() == "null":
        return None
    if value.startswith("[") and value.endswith("]"):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            body = value[1:-1].strip()
            if not body:
                return []
            return [clean(part) for part in body.split(",")]
    return value


def yaml_block_to_dict(block: str) -> dict:
    result: dict = {}
    current_key = None
    for raw in block.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.lstrip().startswith("- ") and current_key:
            result.setdefault(current_key, []).append(parse_scalar(line.lstrip()[2:]))
            continue
        match = re.match(r"^\s*([A-Za-z0-9_ -]+):\s*(.*)$", line)
        if not match:
            continue
        key = match.group(1).strip()
        value = match.group(2).strip()
        current_key = key
        if value == "":
            result[key] = []
        else:
            result[key] = parse_scalar(value)
    return result


def extract_frontmatter(text: str) -> dict:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    return yaml_block_to_dict(text[4:end])


def fenced_block_after(text: str, heading: str) -> str:
    start = text.find(heading)
    if start == -1:
        return ""
    fenced = re.search(r"```(?:yaml|mermaid)?\n(.*?)\n```", text[start:], re.S)
    return fenced.group(1) if fenced else ""


def section_after(text: str, heading: str) -> str:
    start = text.find(heading)
    if start == -1:
        return ""
    body = text[start + len(heading):]
    next_heading = re.search(r"\n##\s+", body)
    if next_heading:
        body = body[: next_heading.start()]
    return body.strip()


def parse_decision_nodes(block: str) -> list[dict]:
    nodes: list[dict] = []
    current: dict | None = None
    for raw in block.splitlines():
        line = raw.rstrip()
        if line.startswith("- node_id:"):
            if current:
                nodes.append(current)
            current = {"node_id": clean(line.split(":", 1)[1]), "type": "unknown"}
            continue
        if not current:
            continue
        match = re.match(r"^\s+([A-Za-z0-9_]+):\s*(.*)$", line)
        if match:
            current[match.group(1)] = parse_scalar(match.group(2))
    if current:
        nodes.append(current)
    return nodes


def parse_manual_notes(text: str) -> list[dict]:
    notes = []
    body = section_after(text, "## Source-Confirmed Decision Notes")
    for raw in body.splitlines():
        line = raw.strip()
        if not line.startswith("- "):
            continue
        note = clean(line[2:])
        if not note:
            continue
        node_type = "action" if any(marker in note for marker in ["建议", "派工", "ACC", "跳转", "检查"]) else "ask"
        notes.append(
            {
                "node_id": f"n{len(notes) + 1:03d}",
                "type": node_type,
                "source_slide": "source_page_or_node",
                "text": note,
                "needs_source_confirmation": True,
            }
        )
    return notes


def parse_dc_codes(text: str) -> list[str]:
    marker_block = fenced_block_after(text, "## Source-Derived Markers")
    marker_data = yaml_block_to_dict(marker_block)
    codes = marker_data.get("dc_codes") or []
    if isinstance(codes, str):
        codes = [codes]
    dc_block = fenced_block_after(text, "## DC Codes")
    for match in re.finditer(r'code:\s*["\']?([^"\'\n]+)', dc_block):
        codes.append(clean(match.group(1)))
    seen = []
    for code in codes:
        if code and code not in seen:
            seen.append(code)
    return seen


def parse_action_markers(text: str) -> dict:
    block = fenced_block_after(text, "## Source-Derived Markers")
    data = yaml_block_to_dict(block)
    markers = {
        "acc": bool(data.get("acc_or_phone_resolution", False)),
        "dispatch": bool(data.get("dispatch_or_onsite", False)),
        "transfer": bool(data.get("transfer_or_specialist", False)),
        "video_required": bool(data.get("video_required_or_mentioned", False)),
    }
    output = yaml_block_to_dict(fenced_block_after(text, "## Execution Output"))
    if not any(markers[key] for key in ["acc", "dispatch", "transfer"]):
        action_type = clean(str(output.get("action_type", "unknown")))
        if action_type in markers:
            markers[action_type] = True
    if "video_required" in output:
        markers["video_required"] = bool(output["video_required"])
    return markers


def outcome_type(markers: dict) -> str:
    if markers.get("dispatch"):
        return "dispatch"
    if markers.get("transfer"):
        return "transfer"
    if markers.get("acc"):
        return "acc"
    return "unknown"


def markdown_list(values: list[str]) -> str:
    if not values:
        return "- 未抽取到触发词"
    return "\n".join(f"- {value}" for value in values)


def unique(values: list[str]) -> list[str]:
    seen = []
    for value in values:
        if value and value not in seen:
            seen.append(value)
    return seen


def sanitize_keyword(value: str) -> str:
    value = mermaid_label(value, limit=48)
    if any(marker in value for marker in ["请问", "请确认", "是否", "有没有", "？", "?"]):
        return ""
    if value.startswith(("是", "否", "有", "无")) and len(value) <= 8:
        return ""
    return value


def sanitize_keywords(values: list[str]) -> list[str]:
    return unique([keyword for keyword in (sanitize_keyword(value) for value in values) if keyword])


def yaml_frontmatter_list(values: list[str], indent: str = "  ") -> str:
    if not values:
        return "  []"
    return "\n".join(f"{indent}- {json.dumps(value, ensure_ascii=False)}" for value in values)


def mermaid_label(value: str, limit: int = 64) -> str:
    value = re.sub(r"\s+", " ", clean(str(value)))
    replacements = [
        ("请问", ""),
        ("请您", ""),
        ("请", ""),
        ("您看下", ""),
        ("您检查", "检查"),
        ("您可以", ""),
        ("您", ""),
        ("我为", ""),
        ("为您", ""),
        ("建议您", ""),
        ("好的，", ""),
        ("好的,", ""),
        ("我们", ""),
        ("已经帮", ""),
    ]
    for old, new in replacements:
        value = value.replace(old, new)
    value = value.strip(" ，。")
    if len(value) > limit:
        value = value[: limit - 1] + "…"
    return value.replace('"', "'").replace("[", "（").replace("]", "）")


def node_shape(node: dict) -> str:
    label = mermaid_label(node.get("text", "未命名节点"))
    node_id = node["node_id"]
    if node.get("type") in {"ask", "branch"}:
        return f'  {node_id}{{"{label}"}}'
    return f'  {node_id}["{label}"]'


def build_mermaid(issue_type: str, nodes: list[dict], result_type: str) -> str:
    lines = ["flowchart TD", f'  start["{mermaid_label(issue_type)}"]']
    if not nodes:
        lines.append(f'  r001["结果：{result_type}"]')
        lines.append("  start --> r001")
        return "\n".join(lines)

    for node in nodes:
        lines.append(node_shape(node))
    lines.append(f'  r001["结果：{result_type}"]')
    lines.append(f"  start --> {nodes[0]['node_id']}")
    for index in range(len(nodes) - 1):
        current = nodes[index]
        nxt = nodes[index + 1]
        if current.get("type") == "branch":
            label = mermaid_label(current.get("text", "分支"), 24).replace("|", "/")
            lines.append(f"  {current['node_id']} -->|{label}| {nxt['node_id']}")
        else:
            lines.append(f"  {current['node_id']} --> {nxt['node_id']}")
    lines.append(f"  {nodes[-1]['node_id']} --> r001")
    return "\n".join(lines)


def first_h1(text: str) -> str:
    match = re.search(r"^#\s+(.+)$", text, re.M)
    return clean(match.group(1)) if match else "未命名故障"


def parse_source_data(text: str) -> dict:
    block = fenced_block_after(text, "## Source Scope") or fenced_block_after(text, "## Source")
    return yaml_block_to_dict(block)


def parse_output_data(text: str) -> dict:
    return yaml_block_to_dict(fenced_block_after(text, "## Execution Output"))


def derive_device_issue(title: str, output: dict) -> tuple[str, str]:
    device = output.get("device_type")
    issue = output.get("issue_type")
    variables = output.get("variables")
    if not device and isinstance(variables, dict):
        device = variables.get("device_type")
    if not issue and isinstance(variables, dict):
        issue = variables.get("issue_type")
    if " - " in title:
        left, right = title.split(" - ", 1)
        device = device or left
        issue = issue or right
    return clean(str(device or "")), clean(str(issue or title))


def read_skill(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    frontmatter = extract_frontmatter(text)
    source = parse_source_data(text)
    output = parse_output_data(text)
    title = first_h1(text)
    device_type, issue_type = derive_device_issue(title, output)
    nodes = parse_decision_nodes(fenced_block_after(text, "## Source-Derived Decision Nodes"))
    if not nodes:
        nodes = parse_manual_notes(text)
    dc_codes = parse_dc_codes(text)
    markers = parse_action_markers(text)
    entry_keywords = frontmatter.get("entry_keywords") or []
    if isinstance(entry_keywords, str):
        entry_keywords = [entry_keywords]
    for value in [device_type, issue_type]:
        if value and value not in entry_keywords:
            entry_keywords.insert(0, value)
    entry_keywords = sanitize_keywords(entry_keywords)
    return {
        "path": path,
        "title": title,
        "name": clean(str(frontmatter.get("name") or path.stem)),
        "device_type": device_type or "未识别设备",
        "issue_type": issue_type,
        "entry_keywords": entry_keywords,
        "source": source,
        "output": output,
        "nodes": nodes,
        "dc_codes": dc_codes,
        "markers": markers,
        "outcome_type": outcome_type(markers),
    }


def batch_and_device(path: Path) -> tuple[str, str]:
    rel = path.relative_to(SOURCE_ROOT)
    return rel.parts[0], rel.parts[1]


def write_flow_skill(item: dict) -> Path:
    batch_name, device_dir = batch_and_device(item["path"])
    out_dir = OUT_ROOT / batch_name / device_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{item['name']}-flow.md"
    source = item["source"]
    slides = source.get("source_slides") or []
    if isinstance(slides, str):
        slides = [slides]
    if not slides and source.get("source_page_or_node"):
        slides = [source["source_page_or_node"]]
    source_file = source.get("source_file", "unknown")
    extracted_text = source.get("extracted_text", "unknown")
    needs_source_confirmation = source.get("needs_source_confirmation", True)
    conversion_status = source.get("conversion_status", "partial")
    result_type = item["outcome_type"]
    dc_code = ", ".join(item["dc_codes"]) if item["dc_codes"] else "null"
    content = f"""---
name: {item['name']}-flow
device_type: {item['device_type']}
issue_type: {item['issue_type']}
source_batch: {batch_name}
source_file: {source_file}
needs_source_confirmation: {str(bool(needs_source_confirmation)).lower()}
entry_keywords:
{yaml_frontmatter_list(item['entry_keywords'])}
---

# {item['device_type']} - {item['issue_type']}

## Trigger Keywords

{markdown_list(item['entry_keywords'])}

## Flow

```mermaid
{build_mermaid(item['issue_type'], item['nodes'], result_type)}
```

## Results

| Result Node | Result Type | DC Code | Video Required |
| --- | --- | --- | --- |
| r001 | {result_type} | {dc_code} | {str(bool(item['markers'].get('video_required'))).lower()} |

## Source Trace

- Source slide: {", ".join(map(str, slides)) if slides else "unknown"}
- Original extracted text: `{extracted_text}`
- Original generated skill: `{item['path'].relative_to(ROOT)}`
- Conversion status: `{conversion_status}`
- Connector validation: `needs_source_confirmation`
"""
    for marker in TALK_TRACK_MARKERS:
        if marker in content:
            raise ValueError(f"Talk-track marker leaked into {out_path}: {marker}")
    out_path.write_text(content, encoding="utf-8")
    return out_path


def write_indexes(rows: list[dict]) -> None:
    batch_rows: dict[str, list[dict]] = {}
    for row in rows:
        batch_rows.setdefault(row["batch"], []).append(row)

    index_lines = [
        "# Fault Tree Flow Skills",
        "",
        "This directory contains isolated Markdown + Mermaid flow maps derived from `machine-troubleshooting-skills/`.",
        "They are for route/graph lookup by other agents and intentionally exclude talk-track and execution-rule sections.",
        "",
        "| Batch | Device | Issue | Keywords | Flow File |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in sorted(rows, key=lambda value: (value["batch"], value["device_dir"], value["issue"])):
        keywords = ", ".join(row["keywords"][:6])
        index_lines.append(
            f"| `{row['batch']}` | `{row['device_dir']}` | {row['issue']} | {keywords} | `{row['path']}` |"
        )
    (OUT_ROOT / "README.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")

    for batch, batch_items in batch_rows.items():
        lines = [
            f"# {batch} Flow Index",
            "",
            "| Device | Issue | Flow File |",
            "| --- | --- | --- |",
        ]
        for row in sorted(batch_items, key=lambda value: (value["device_dir"], value["issue"])):
            lines.append(f"| `{row['device_dir']}` | {row['issue']} | `{row['path']}` |")
        (OUT_ROOT / batch / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    if OUT_ROOT.exists():
        shutil.rmtree(OUT_ROOT)
    OUT_ROOT.mkdir(parents=True)
    skill_paths = sorted(SOURCE_ROOT.glob("batch-*/**/skills/*.md"))
    rows = []
    for skill_path in skill_paths:
        item = read_skill(skill_path)
        out_path = write_flow_skill(item)
        batch, device_dir = batch_and_device(skill_path)
        rows.append(
            {
                "batch": batch,
                "device_dir": device_dir,
                "issue": item["issue_type"],
                "keywords": item["entry_keywords"],
                "path": out_path.relative_to(ROOT).as_posix(),
            }
        )
    write_indexes(rows)
    print(f"Generated {len(rows)} flow skill files under {OUT_ROOT.relative_to(ROOT)}")
    print(f"Codex skill target: {CODEX_SKILL.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
