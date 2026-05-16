# Production Pilot Runbook

This runbook is for controlled production trial of the generated troubleshooting Skill Packs.

## Current Readiness

The generated packs are ready for pilot use, not strict fully autonomous production.

- Use the packs for operator-assisted diagnosis and routing.
- Keep `needs_source_confirmation: true` visible in downstream execution.
- Do not let the agent invent missing branches, DC codes, model rules, video IDs, or repair conclusions.
- Escalate to manual triage when the user's symptom does not clearly match the device router.

## Required Gate Before Use

Run this before each release:

```bash
python3 scripts/validate_production_readiness.py --mode pilot
```

Only run `python3 scripts/generate_skill_packs.py` in a local workspace where
`source-ppts/extracted-text/` has been restored. Only run
`python3 scripts/extract_reference_files.py` when `source-ppts/raw/` has also
been restored locally. The pushed repository intentionally excludes original
PPT/PDF/XLSX/PNG source files and source extraction intermediates.

The pilot gate must exit with zero blockers. The generated report is:

```text
machine-troubleshooting-skills/production-readiness.md
```

Strict mode is intentionally harder:

```bash
python3 scripts/validate_production_readiness.py --mode strict
```

Strict mode should fail until PPT connector geometry and external fault-code meanings are business-validated and selected flows are marked `converted`.

## Runtime Policy

1. Route by device first, then issue.
2. Ask one diagnostic question at a time.
3. Preserve the user's original symptom and visible error code.
4. If the skill outputs `dispatch`, treat it as a service recommendation that still follows company dispatch policy.
5. If a branch references PDF/XLSX fault-code material, show the source path and keep manual confirmation.
6. If multiple routes match, set `needs_manual_triage: true`.
7. If safety, teardown, internal electrical work, gas work, or unclear model-specific instructions appear, stop self-help and escalate.

## Pilot Scope

Good first pilot scope:

- High-frequency hotline triage.
- Operator-side assistant mode.
- Knowledge retrieval and routing.
- DC/ACC/dispatch marker suggestion with human confirmation.

Do not use yet for:

- Fully automated customer-facing repair decisions.
- Automatic dispatch without operator confirmation.
- Warranty or cost determination.
- Model-specific fault-code final interpretation from PDF/XLSX extracts without business validation.

## Promotion Criteria

A device pack can move from pilot to strict production after:

- Original PPT visual connector geometry is checked for every routed branch.
- External PDF/XLSX/PNG reference meanings are validated by the business owner.
- Critical routes have sampled live-case review.
- The relevant child skills are changed from `conversion_status: partial` to `converted`.
- `scripts/validate_production_readiness.py --mode strict` passes for the promoted scope.
