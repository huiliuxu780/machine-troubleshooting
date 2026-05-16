---
name: gas-hob-router
description: Route 燃气灶 user faults to source-derived child skills.
---

# 燃气灶 Device Router

## Source

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_燃气灶故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_燃气灶故障树_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 点不着火/点火困难 | 点不着火, 点火困难, No ignition, Ignition problem | `gas-hob-no-ignition` |
| 保不住火 | 保不住火, 手一松就熄灭 | `gas-hob-flame-goes-out` |
| 点火时间长 | 点火时间长 | `gas-hob-slow-ignition` |
| 火焰异常 | 火焰异常 | `gas-hob-flame-abnormal` |
| 显示异常 | 显示异常, 故障代码 | `gas-hob-display-error` |
| 按键不灵/锁定 | 按键不灵, 锁定 | `gas-hob-button-lock` |
| 声音问题 | 声音问题, 噪音, 异响 | `gas-hob-noise` |
| 烟机联动 | 烟机联动, 联动功能, 连接配对 | `gas-hob-hood-linkage` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
