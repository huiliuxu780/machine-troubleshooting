# Codex Batch Instruction

Use this batch when routing source-derived machine troubleshooting flows.

1. Read `batch-09/global-router.md`.
2. Enter the matching device pack's `device-router.md`.
3. Use exactly one child skill at a time.
4. Ask one diagnostic question at a time.
5. Preserve DC/ACC/dispatch/transfer/video markers from the child skill.
6. Do not invent missing source rules; keep `needs_source_confirmation: true` when unclear.
7. Escalate to manual triage when the user's symptom spans multiple devices or conflicting flows.
