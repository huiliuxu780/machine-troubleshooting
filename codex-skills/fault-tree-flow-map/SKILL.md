---
name: fault-tree-flow-map
description: Use when another agent needs to route appliance or smart-device faults by Markdown Mermaid fault-tree flow maps, trigger keywords, result nodes, or source-traced troubleshooting graph relationships.
---

# Fault Tree Flow Map

Use this skill to read the isolated flow-map pack at `fault-tree-flow-skills/`.
This pack is separate from `codex-skills/multi-batch-machine-troubleshooting/`
and must not modify or depend on that execution-oriented skill at runtime.

## Contract

- Treat each `fault-tree-flow-skills/batch-*/<device>/*-flow.md` file as a
  source-traced Markdown Mermaid flow map.
- Match `entry_keywords` first, then inspect `## Flow`, then return the matching
  `## Results` row and `## Source Trace`.
- Use Mermaid node labels as graph labels only. Do not convert them into customer
  scripts or conversation wording.
- Keep `needs_source_confirmation: true` as a hard warning that PPT connector
  geometry has not been visually validated.
- Do not invent missing edges, DC codes, video requirements, ACC handling, or
  dispatch outcomes.

## Routing Order

1. Open `fault-tree-flow-skills/README.md` and match device or symptom keywords.
2. Open the referenced `*-flow.md` file.
3. Confirm the frontmatter `device_type`, `issue_type`, and `entry_keywords`.
4. Traverse the Mermaid `flowchart TD` conservatively from `start` to `r001`.
5. Return only structured facts: target flow file, matched trigger, result type,
   DC code, video flag, source slide, and confirmation status.

## Output Shape

```yaml
target_flow: string
matched_keywords: []
result_node: r001
result_type: unknown | self_help | acc | dispatch | transfer | close
dc_code: string | null
video_required: boolean
source_trace: string
needs_source_confirmation: boolean
```

## Boundaries

- This skill is a graph/reference layer, not a customer-service execution layer.
- Do not read `User Information To Collect`, `Operating Rules`, or `Talk Tracks`
  from the original execution skill packs.
- Do not use these flow maps as production-confirmed connector geometry until
  the original PPT visual flow has been validated.
