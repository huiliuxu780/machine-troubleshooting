---
name: multi-batch-machine-troubleshooting
description: Use when converting appliance or smart-device troubleshooting PPT fault trees into batch-managed Agent/Codex skill packs, routing user faults to device flows, or preserving DC/ACC/dispatch/video business logic.
---

# Multi-Batch Machine Troubleshooting

## Purpose

Convert enterprise appliance and smart-device troubleshooting PPT fault trees into executable Skill Pack Markdown that preserves original branch logic, service decisions, and batch coverage.

## When to Use

Use this skill when the source material is a fault tree, hotline consultation tree, device troubleshooting PPT, or business flow containing appliance issues such as power failure, no heating, no cooling, alarms, E codes, door/keyboard/fan/accessory problems, app pairing, device offline, ACC, dispatch, video, or user accept/reject marks.

Do not invent missing diagnosis branches. If a PPT node, condition, DC code, ACC rule, dispatch rule, or video rule is unclear, mark it as `needs_source_confirmation: true`.

## Output Contract

Each batch must include:

- `README.md`
- `global-router.md`
- `global-data-contract.md`
- `batch-coverage-map.md`
- `codex-batch-instruction.md`

Each device pack should include:

- `README.md`
- `device-router.md`
- `skills/<issue-skill-name>.md`
- `coverage-map.md`
- `source-extract.md`
- `reference-files.md` when related PDF/XLSX/PNG references exist

Shared rules live under `machine-troubleshooting-skills/shared/`.

Current local generated full-source pass:

- `machine-troubleshooting-skills/generated-batches-index.md`
- `machine-troubleshooting-skills/batch-03/` through `machine-troubleshooting-skills/batch-09/`
- ZIP outputs in `machine-troubleshooting-skills/dist/`

Treat these generated packs as first-pass `partial` conversions until visual PPT
connector validation is complete. Related source and reference extraction
intermediates are local-only; published packs keep trace paths and guardrails
until fault-code meanings are business-validated.

## Conversion Workflow

1. Extract device type, issue entries, and business nodes from the PPT.
2. Build or update the batch-level router.
3. Build or update the device router.
4. Create one child skill per major fault entry.
5. Preserve source branch order and labels.
6. Normalize all execution fields using the data contract.
7. Add coverage status for every source entry: `converted`, `partial`, `blocked`, or `not_started`.
8. Record uncertain or missing source data instead of guessing.

## Routing Rules

Match user input in this order:

1. Device type: refrigerator, microwave, oven, disinfection cabinet, dishwasher, dryer, vacuum cleaner, stand mixer, egg beater, heated blender, steam oven, smart consultation.
2. Issue type: power, no work, no heat, no cooling, alarm, E code, noise, door, drawer, button, fan, accessory, water, cleaning, cooking, app connection, pairing, offline.
3. Source-specific keywords from the device pack.
4. Fallback to the nearest device router with `needs_manual_triage: true`.

## Required Fields

Use these normalized fields in every child skill:

```yaml
skill_name: string
device_type: string
issue_type: string
source_batch: string
source_file: string
source_page_or_node: string
entry_keywords: []
applicable_scenarios: []
not_applicable_scenarios: []
required_user_info: []
variables: []
decision_nodes: []
dc_code: string | null
action_type: self_help | acc | dispatch | close | transfer | unknown
video_required: true | false
user_acceptance_required: true | false
needs_source_confirmation: true | false
```

Variable format:

```yaml
- variable_name: power_status
  type: boolean
  description: 电源是否正常
```

Decision node format:

```yaml
- node_id: n001
  question: 用户需要确认的问题
  condition: 判断条件
  yes_next: n002
  no_next: action_dispatch
  dc_code: null
  action_type: unknown
  video_required: false
```

## Child Skill Template

````markdown
---
name: device-issue-name
description: Use when diagnosing [device] [issue] from the enterprise troubleshooting flow.
---

# Device Issue Name

## Applicability

- Applies when:
- Does not apply when:

## User Information To Collect

- Device model:
- Symptom:
- Power status:
- Error code:
- Recent operation:

## Variables

```yaml
- variable_name: example
  type: string
  description: Replace with source variable
```

## Flow

```mermaid
flowchart TD
  A["Start"] --> B["Ask source-confirmed question"]
  B --> C{"Condition"}
  C -->|Yes| D["Self-help / ACC / dispatch"]
  C -->|No| E["Next source node"]
```

## Execution Output

```yaml
output:
  target_skill: device-issue-name
  dc_code: null
  action_type: unknown
  video_required: false
  variables: {}
  needs_source_confirmation: true
```

## Talk Tracks

- Ask one diagnostic question at a time.
- Do not promise repair results.
- If dispatch or ACC is required by the source flow, output the action field clearly.
````

## Quality Bar

Before finishing a batch, verify:

- Every PPT entry appears in the coverage map.
- Every generated child skill has normalized fields.
- No undocumented DC/ACC/dispatch/video rule was invented.
- Unclear nodes are marked with `needs_source_confirmation: true`.
- Mermaid diagrams match the branch order in the source flow.
