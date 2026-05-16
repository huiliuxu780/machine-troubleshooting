---
name: steam-oven-router
description: Route 蒸箱 user faults to source-derived child skills.
---

# 蒸箱 Device Router

## Source

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_蒸箱故障树_V1.1.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_蒸箱故障树_V1.1.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `steam-oven-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `steam-oven-not-working` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `steam-oven-display-error` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `steam-oven-door-problem` |
| 按键问题 | 按键, 触摸, 面板 | `steam-oven-button-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `steam-oven-light-not-working` |
| 漏水 | 漏水, 积水, 冷凝水 | `steam-oven-water-leak` |
| 水路/出水问题 | 出水, 不出水, 水量, 水压, 进水, 排水 | `steam-oven-water-output` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
