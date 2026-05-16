# Machine Troubleshooting Skills

This folder stores batch-managed Skill Packs converted from appliance and smart-device troubleshooting PPT fault trees.

## Structure

```text
machine-troubleshooting-skills/
  batch-01/
  batch-02/
  batch-03/ ... batch-09/
  dist/
  shared/
```

`batch-01` and `batch-02` are earlier hand/sample conversion batches. `batch-03` through
`batch-09` are the generated full-source first pass from all 35 extracted PPT files.

## Principles

- Preserve original business rules and branch logic.
- Normalize execution fields for Agent/Codex use.
- Manage every PPT conversion by batch.
- Keep each device pack independently callable.
- Mark unclear source logic as `needs_source_confirmation: true`; do not guess.

## Codex Skill

The Codex-triggerable skill lives at:

```text
codex-skills/multi-batch-machine-troubleshooting/SKILL.md
```

The generated flow-map reference skill lives at:

```text
codex-skills/fault-tree-flow-map/SKILL.md
fault-tree-flow-skills/
```

## Source Policy

Original PPT/PDF/XLSX/PNG files and source extraction intermediates are
intentionally local-only and are ignored by Git:

```text
source-ppts/raw/
source-ppts/extracted-text/
source-ppts/extracted-references/
```

The repository carries the generated documentation, scripts, batch packs,
runbooks, reports, and ZIP deliverables.

Received source archive notes and generated outputs are tracked in:

```text
source-ppts/README.md
machine-troubleshooting-skills/source-ingestion-report.md
machine-troubleshooting-skills/generated-batches-index.md
machine-troubleshooting-skills/production-runbook.md
machine-troubleshooting-skills/production-launch-checklist.md
machine-troubleshooting-skills/production-operator-manual.md
machine-troubleshooting-skills/production-readiness.md
machine-troubleshooting-skills/production-readiness-strict.md
machine-troubleshooting-skills/release-manifest.md
```

## Generated Full-Source Pass

The generated full-source pass contains:

- 35 source PPT files
- 7 generated batches: `batch-03` through `batch-09`
- 234 generated child skills
- ZIP outputs under `machine-troubleshooting-skills/dist/`

All generated skills are intentionally marked `partial` and
`needs_source_confirmation: true` until the original PPT visual connectors and
external reference file meanings are validated.

Generated child skills now include source-derived `decision_nodes` extracted
from PPT text. Related PDF/XLSX/PNG reference files are linked into matching
device packs as trace paths in `reference-files.md`; their extracted source
intermediates are not published. Reference meanings still require business
validation before being treated as structured code tables.

## Production Gate

Before using the packs in a controlled production pilot, run:

```bash
python3 scripts/validate_production_readiness.py --mode pilot
```

To build the sanitized pilot delivery package:

```bash
python3 scripts/generate_fault_tree_flow_skills.py
python3 scripts/build_production_package.py
```

The package is written to:

```text
machine-troubleshooting-skills/dist/production-pilot-package.zip
```

Run `python3 scripts/generate_skill_packs.py` only in a local workspace where
`source-ppts/extracted-text/` has been restored. Run
`python3 scripts/extract_reference_files.py` only when `source-ppts/raw/` has
also been restored locally.

Pilot mode permits `partial` skills only because every generated child skill
keeps `needs_source_confirmation: true`. Strict mode should be used only after
PPT visual connector validation and business validation of reference fault-code
meanings.

The repository intentionally excludes both original source files and extracted
source intermediates. The committed generated packs are the production pilot
artifact.
