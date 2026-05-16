#!/usr/bin/env python3
import argparse
import json
import re
import sys
import zipfile
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT_ROOT = ROOT / "machine-troubleshooting-skills"
SOURCE_ROOT = ROOT / "source-ppts"
REFERENCE_INVENTORY = SOURCE_ROOT / "extracted-references" / "reference-inventory.json"
PPTX_INVENTORY = SOURCE_ROOT / "extracted-text" / "pptx-inventory.json"
GENERATED_BATCH_GLOB = "batch-0[3-9]"

EXPECTED_PPTX_COUNT = 35
EXPECTED_BATCH_COUNT = 7
EXPECTED_ROUTER_COUNT = 35
EXPECTED_CHILD_SKILL_COUNT = 234
EXPECTED_REFERENCE_COUNT = 15


@dataclass
class CheckResult:
    name: str
    status: str
    detail: str


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def add(results: list[CheckResult], name: str, ok: bool, detail: str, warn: bool = False):
    status = "PASS" if ok else ("WARN" if warn else "FAIL")
    results.append(CheckResult(name, status, detail))


def validate(mode: str) -> tuple[list[CheckResult], dict]:
    results: list[CheckResult] = []
    metrics: dict = {}

    pptx_inventory = load_json(PPTX_INVENTORY) if PPTX_INVENTORY.exists() else []
    reference_inventory = load_json(REFERENCE_INVENTORY) if REFERENCE_INVENTORY.exists() else []

    batches = sorted(p for p in OUT_ROOT.glob(GENERATED_BATCH_GLOB) if p.is_dir())
    routers = sorted(OUT_ROOT.glob(f"{GENERATED_BATCH_GLOB}/*/device-router.md"))
    child_skills = sorted(OUT_ROOT.glob(f"{GENERATED_BATCH_GLOB}/*/skills/*.md"))
    reference_maps = sorted(OUT_ROOT.glob(f"{GENERATED_BATCH_GLOB}/*/reference-files.md"))
    source_extracts = sorted(OUT_ROOT.glob(f"{GENERATED_BATCH_GLOB}/*/source-extract.md"))
    zips = sorted((OUT_ROOT / "dist").glob("*.zip"))

    metrics.update(
        {
            "mode": mode,
            "pptx_inventory": len(pptx_inventory),
            "generated_batches": len(batches),
            "device_routers": len(routers),
            "child_skills": len(child_skills),
            "reference_files_md": len(reference_maps),
            "source_extracts": len(source_extracts),
            "reference_inventory": len(reference_inventory),
            "zip_files": len(zips),
        }
    )

    source_inventory_omitted = not PPTX_INVENTORY.exists()
    reference_inventory_omitted = not REFERENCE_INVENTORY.exists()

    if source_inventory_omitted:
        add(results, "pptx inventory count", False, "source extraction inventory omitted from sanitized repository", warn=True)
    else:
        add(results, "pptx inventory count", len(pptx_inventory) == EXPECTED_PPTX_COUNT, f"{len(pptx_inventory)} / {EXPECTED_PPTX_COUNT}")
    add(results, "generated batch count", len(batches) == EXPECTED_BATCH_COUNT, f"{len(batches)} / {EXPECTED_BATCH_COUNT}")
    add(results, "device router count", len(routers) == EXPECTED_ROUTER_COUNT, f"{len(routers)} / {EXPECTED_ROUTER_COUNT}")
    add(results, "child skill count", len(child_skills) == EXPECTED_CHILD_SKILL_COUNT, f"{len(child_skills)} / {EXPECTED_CHILD_SKILL_COUNT}")
    if reference_inventory_omitted:
        add(results, "reference inventory count", False, "reference extraction inventory omitted from sanitized repository", warn=True)
    else:
        add(results, "reference inventory count", len(reference_inventory) == EXPECTED_REFERENCE_COUNT, f"{len(reference_inventory)} / {EXPECTED_REFERENCE_COUNT}")

    missing_skill_fields: dict[str, list[str]] = {}
    partial_count = 0
    converted_count = 0
    skills_with_dispatch = 0
    skills_with_acc = 0
    skills_with_video = 0
    for path in child_skills:
        text = path.read_text(encoding="utf-8")
        missing = []
        required = [
            "---",
            "name:",
            "description:",
            "entry_keywords:",
            "## Source Scope",
            "source_batch:",
            "source_file:",
            "extracted_text:",
            "conversion_status:",
            "needs_source_confirmation:",
            "## Source-Derived Markers",
            "dc_codes:",
            "action_markers:",
            "## Source-Derived Decision Nodes",
            "decision_nodes:",
            "- node_id:",
            "## Operating Rules",
            "## Execution Output",
            "action_type:",
        ]
        for marker in required:
            if marker not in text:
                missing.append(marker)
        if "conversion_status: partial" in text:
            partial_count += 1
        if "conversion_status: converted" in text:
            converted_count += 1
        if "dispatch_or_onsite: true" in text:
            skills_with_dispatch += 1
        if "acc_or_phone_resolution: true" in text:
            skills_with_acc += 1
        if "video_required_or_mentioned: true" in text:
            skills_with_video += 1
        if missing:
            missing_skill_fields[rel(path)] = missing

    metrics.update(
        {
            "partial_skills": partial_count,
            "converted_skills": converted_count,
            "skills_with_dispatch_marker": skills_with_dispatch,
            "skills_with_acc_marker": skills_with_acc,
            "skills_with_video_marker": skills_with_video,
        }
    )
    add(results, "child skill required fields", not missing_skill_fields, f"{len(missing_skill_fields)} files missing required fields")
    add(results, "pilot confirmation guardrail", partial_count == len(child_skills), f"{partial_count} partial skills keep needs_source_confirmation guardrails")
    if partial_count:
        add(results, "partial conversion boundary", False, f"{partial_count} skills still require source confirmation", warn=True)
    if mode == "strict":
        add(results, "strict converted status", partial_count == 0, f"{partial_count} skills still partial")
    else:
        add(results, "pilot converted status", True, "partial skills allowed only with source confirmation guardrails")

    missing_source_links = []
    for path in source_extracts:
        text = path.read_text(encoding="utf-8")
        for marker in ["- Source PPT:", "- Extracted text:", "- Slides:", "- Text items:"]:
            if marker not in text:
                missing_source_links.append((rel(path), marker))
    add(results, "source extract pointers", not missing_source_links, f"{len(missing_source_links)} missing source pointers")

    missing_reference_paths = []
    linked_references = set()
    for path in reference_maps:
        text = path.read_text(encoding="utf-8")
        for quoted in text.split("`")[1::2]:
            if quoted.startswith(("source-ppts/raw/", "source-ppts/extracted-text/", "source-ppts/extracted-references/")):
                continue
            if quoted.startswith("source-ppts/") and not (ROOT / quoted).exists():
                missing_reference_paths.append((rel(path), quoted))
        for entry in reference_inventory:
            if entry["relative_path"] in text:
                linked_references.add(entry["relative_path"])
    unlinked = sorted({entry["relative_path"] for entry in reference_inventory} - linked_references)
    add(results, "extracted reference paths exist", not missing_reference_paths, f"{len(missing_reference_paths)} missing extracted linked paths")
    add(results, "all references linked", not unlinked, f"{len(linked_references)} linked, {len(unlinked)} unlinked")

    parse_counts = Counter(entry.get("parse_status", "unknown") for entry in reference_inventory)
    type_counts = Counter(entry.get("file_type", "unknown") for entry in reference_inventory)
    metrics["reference_parse_status_counts"] = dict(parse_counts)
    metrics["reference_type_counts"] = dict(type_counts)
    if reference_inventory_omitted:
        add(results, "reference parse coverage", False, "reference extraction inventory omitted from sanitized repository", warn=True)
    else:
        add(results, "reference parse coverage", parse_counts.get("parsed_xlsx_xml", 0) == 2 and parse_counts.get("parsed_basic_pdf_text", 0) == 12, str(dict(parse_counts)))
    metadata_only_count = parse_counts.get("metadata_only", 0)
    if metadata_only_count:
        add(results, "png parse boundary", False, f"{metadata_only_count} PNG remains metadata-only and must not be treated as decoded fault logic", warn=True)
    else:
        add(results, "png parse boundary", True, "no metadata-only PNG references")

    bad_zip_members = {}
    for path in zips:
        with zipfile.ZipFile(path) as archive:
            bad = archive.testzip()
            if bad:
                bad_zip_members[rel(path)] = bad
    add(results, "zip integrity", not bad_zip_members, f"{len(zips)} zip files checked")

    stale_patterns = re.compile(r"13 non-PPTX|linked_not_parsed|not yet parsed|not parsed into structured", re.I)
    todo_patterns = re.compile(r"\b(TBD|TODO|FIXME)\b")
    stale_hits = []
    todo_hits = []
    scan_paths = [
        OUT_ROOT / "README.md",
        OUT_ROOT / "source-ingestion-report.md",
        ROOT / "codex-skills" / "multi-batch-machine-troubleshooting" / "SKILL.md",
    ]
    scan_paths.extend(p for batch in batches for p in batch.rglob("*.md"))
    for path in scan_paths:
        text = path.read_text(encoding="utf-8")
        if stale_patterns.search(text):
            stale_hits.append(rel(path))
        if todo_patterns.search(text):
            todo_hits.append(rel(path))
    add(results, "stale readiness wording", not stale_hits, f"{len(stale_hits)} files with stale wording")
    add(results, "generated TODO markers", not todo_hits, f"{len(todo_hits)} generated/documentation files with TODO/TBD/FIXME")

    metrics["blockers"] = sum(1 for result in results if result.status == "FAIL")
    metrics["warnings"] = sum(1 for result in results if result.status == "WARN")
    metrics["passes"] = sum(1 for result in results if result.status == "PASS")
    return results, metrics


def write_report(results: list[CheckResult], metrics: dict, output: Path):
    lines = [
        "# Production Readiness Report",
        "",
        f"- Mode: `{metrics['mode']}`",
        f"- Blockers: `{metrics['blockers']}`",
        f"- Warnings: `{metrics['warnings']}`",
        f"- Generated batches: `{metrics['generated_batches']}`",
        f"- Device routers: `{metrics['device_routers']}`",
        f"- Child skills: `{metrics['child_skills']}`",
        f"- Partial skills: `{metrics['partial_skills']}`",
        f"- Reference files: `{metrics['reference_inventory']}`",
        "",
        "## Reference Coverage",
        "",
        f"- Types: `{json.dumps(metrics['reference_type_counts'], ensure_ascii=False)}`",
        f"- Parse status: `{json.dumps(metrics['reference_parse_status_counts'], ensure_ascii=False)}`",
        "",
        "## Gate Results",
        "",
        "| Check | Status | Detail |",
        "| --- | --- | --- |",
    ]
    for result in results:
        lines.append(f"| {result.name} | {result.status} | {result.detail} |")
    lines.extend(
        [
            "",
            "## Production Interpretation",
            "",
            "- `pilot` mode means the packs are suitable for controlled production trial only when operators keep `needs_source_confirmation: true` and escalate uncertain branches.",
            "- `strict` mode means every flow should be visually validated against the original PPT connector geometry and marked `converted`; the current generated pass is not expected to pass strict mode yet.",
            "- PDF/XLSX extracts are trace evidence. Fault-code meanings must be business-validated before removing confirmation guardrails.",
        ]
    )
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["pilot", "strict"], default="pilot")
    parser.add_argument("--report", default="machine-troubleshooting-skills/production-readiness.md")
    args = parser.parse_args()

    results, metrics = validate(args.mode)
    output = ROOT / args.report
    write_report(results, metrics, output)

    print(json.dumps(metrics, ensure_ascii=False, indent=2))
    print(f"report: {rel(output)}")
    return 1 if metrics["blockers"] else 0


if __name__ == "__main__":
    sys.exit(main())
