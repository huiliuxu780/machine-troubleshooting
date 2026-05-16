# Production Launch Checklist

Use this checklist when moving the generated Skill Packs into a real support workflow.

## Minimum Go-Live Gate

- Run `python3 scripts/validate_production_readiness.py --mode pilot`.
- Run `python3 scripts/generate_fault_tree_flow_skills.py`.
- Confirm `Blockers: 0` in `machine-troubleshooting-skills/production-readiness.md`.
- Run `python3 scripts/build_production_package.py`.
- Confirm `machine-troubleshooting-skills/dist/production-pilot-package.zip` exists and passes ZIP integrity.
- Confirm `machine-troubleshooting-skills/release-manifest.md` records zero pilot blockers.
- Confirm the pilot owner accepts the warnings for `partial` conversion and metadata-only PNG references.
- Confirm operators can see source file, extracted text file, target skill, action type, and `needs_source_confirmation`.

## Recommended First Pilot Scope

Start with operator-assisted use only:

- Device routing.
- Symptom classification.
- Source excerpt retrieval.
- Suggested DC/ACC/dispatch markers with human confirmation.

Avoid direct customer automation until strict validation passes for the selected device pack.

## Integration Contract

The runtime wrapper should persist these fields for every case:

- user symptom text
- detected device router
- selected child skill
- source PPT path
- source slide list
- `action_type`
- `dc_code`
- `video_required`
- `needs_source_confirmation`
- whether the operator accepted, corrected, or rejected the route

## Operator Rules

- Follow `machine-troubleshooting-skills/production-operator-manual.md`.
- Ask one question at a time.
- Do not skip source confirmation for partial flows.
- Do not auto-dispatch from generated output alone.
- Escalate gas, electrical, teardown, warranty, cost, or unclear model-specific cases.
- Record any wrong route as a feedback item with source PPT and child skill path.

## Daily Pilot Review

Review at least these metrics:

- total routed cases
- route acceptance rate
- manual triage rate
- dispatch disagreement count
- DC code disagreement count
- safety escalation count
- top 10 wrong or ambiguous routes

## Rollback

If route acceptance drops below the pilot threshold or a safety-sensitive error appears:

- Disable generated packs in the runtime wrapper.
- Continue using the original support workflow.
- Keep the captured rejected cases for source correction.
