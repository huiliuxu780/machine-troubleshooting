#!/usr/bin/env python3
import json
import os
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT_ROOT = ROOT / "machine-troubleshooting-skills"
DIST_DIR = OUT_ROOT / "dist"
PACKAGE_PATH = DIST_DIR / "production-pilot-package.zip"
MANIFEST_JSON = OUT_ROOT / "release-manifest.json"
MANIFEST_MD = OUT_ROOT / "release-manifest.md"

SOURCE_ONLY_PREFIXES = (
    "source-ppts/raw/",
    "source-ppts/extracted-text/",
    "source-ppts/extracted-references/",
)

PACKAGE_PREFIXES = (
    "Multi Batch Skill Plan.md",
    "codex-skills/",
    "fault-tree-flow-skills/",
    "machine-troubleshooting-skills/",
    "scripts/",
    "source-ppts/README.md",
    ".gitignore",
)

SKIP_PARTS = {"__pycache__", ".git", ".pytest_cache", ".venv", "node_modules"}


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=check)


def git_lines(args: list[str]) -> list[str]:
    result = run(["git", *args])
    return [line for line in result.stdout.splitlines() if line.strip()]


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def is_packaged(path: Path) -> bool:
    relative = rel(path)
    if any(part in SKIP_PARTS for part in path.parts):
        return False
    if relative == rel(PACKAGE_PATH):
        return False
    if relative.startswith(SOURCE_ONLY_PREFIXES):
        return False
    return any(relative == prefix or relative.startswith(prefix) for prefix in PACKAGE_PREFIXES)


def validate_git_tree() -> list[str]:
    tracked = git_lines(["ls-tree", "-r", "--name-only", "HEAD"])
    leaked = [path for path in tracked if path.startswith(SOURCE_ONLY_PREFIXES)]
    if leaked:
        raise SystemExit("source-only paths are tracked and must not be packaged: " + ", ".join(leaked[:10]))
    return tracked


def run_gate() -> dict:
    pilot = run([sys.executable, "scripts/validate_production_readiness.py", "--mode", "pilot"])
    strict = run(
        [
            sys.executable,
            "scripts/validate_production_readiness.py",
            "--mode",
            "strict",
            "--report",
            "machine-troubleshooting-skills/production-readiness-strict.md",
        ],
        check=False,
    )
    return {
        "pilot_exit_code": pilot.returncode,
        "pilot_stdout": pilot.stdout,
        "strict_exit_code": strict.returncode,
        "strict_stdout": strict.stdout,
    }


def test_zip(path: Path) -> None:
    with zipfile.ZipFile(path) as archive:
        bad = archive.testzip()
        if bad:
            raise SystemExit(f"zip integrity failed for {rel(path)}: {bad}")


def build_package() -> list[str]:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    if PACKAGE_PATH.exists():
        PACKAGE_PATH.unlink()

    packaged: list[str] = []
    with zipfile.ZipFile(PACKAGE_PATH, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file() or not is_packaged(path):
                continue
            relative = rel(path)
            archive.write(path, relative)
            packaged.append(relative)

    test_zip(PACKAGE_PATH)
    return packaged


def parse_metrics(stdout: str) -> dict:
    start = stdout.find("{")
    end = stdout.rfind("}")
    if start == -1 or end == -1:
        return {}
    return json.loads(stdout[start : end + 1])


def write_manifest(tracked: list[str], packaged: list[str], gate: dict) -> dict:
    commit = git_lines(["rev-parse", "HEAD"])[0]
    branch = git_lines(["branch", "--show-current"])[0]
    pilot_metrics = parse_metrics(gate["pilot_stdout"])
    strict_metrics = parse_metrics(gate["strict_stdout"])
    manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "branch": branch,
        "commit": commit,
        "package": rel(PACKAGE_PATH),
        "tracked_files": len(tracked),
        "packaged_files": len(packaged),
        "source_only_prefixes_excluded": list(SOURCE_ONLY_PREFIXES),
        "pilot_gate": {
            "exit_code": gate["pilot_exit_code"],
            "blockers": pilot_metrics.get("blockers"),
            "warnings": pilot_metrics.get("warnings"),
            "child_skills": pilot_metrics.get("child_skills"),
            "device_routers": pilot_metrics.get("device_routers"),
        },
        "strict_gate": {
            "exit_code": gate["strict_exit_code"],
            "blockers": strict_metrics.get("blockers"),
            "warnings": strict_metrics.get("warnings"),
            "expected_to_fail_until_converted": True,
        },
    }
    MANIFEST_JSON.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    MANIFEST_MD.write_text(
        "\n".join(
            [
                "# Release Manifest",
                "",
                f"- Generated at: `{manifest['generated_at']}`",
                f"- Branch: `{branch}`",
                f"- Commit: `{commit}`",
                f"- Package: `{rel(PACKAGE_PATH)}`",
                f"- Tracked files: `{manifest['tracked_files']}`",
                f"- Packaged files: `{manifest['packaged_files']}`",
                "",
                "## Pilot Gate",
                "",
                f"- Exit code: `{manifest['pilot_gate']['exit_code']}`",
                f"- Blockers: `{manifest['pilot_gate']['blockers']}`",
                f"- Warnings: `{manifest['pilot_gate']['warnings']}`",
                f"- Device routers: `{manifest['pilot_gate']['device_routers']}`",
                f"- Child skills: `{manifest['pilot_gate']['child_skills']}`",
                "",
                "## Strict Gate",
                "",
                f"- Exit code: `{manifest['strict_gate']['exit_code']}`",
                f"- Blockers: `{manifest['strict_gate']['blockers']}`",
                f"- Warnings: `{manifest['strict_gate']['warnings']}`",
                "- Strict mode is expected to fail until selected flows are visually validated and marked `converted`.",
                "",
                "## Source Material Policy",
                "",
                "- Original source files and extraction intermediates are excluded from Git and from this package.",
                "- Excluded paths: `source-ppts/raw/`, `source-ppts/extracted-text/`, `source-ppts/extracted-references/`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    return manifest


def main() -> int:
    tracked = validate_git_tree()
    gate = run_gate()
    packaged = build_package()
    manifest = write_manifest(tracked, packaged, gate)
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
