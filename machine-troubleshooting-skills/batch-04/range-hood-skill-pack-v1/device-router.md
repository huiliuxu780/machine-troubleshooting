---
name: range-hood-router
description: Route 烟机 user faults to source-derived child skills.
---

# 烟机 Device Router

## Source

```yaml
source_batch: batch-04
source_file: zip-1/1/GGN_烟机产品故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_烟机产品故障树_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `range-hood-not-working` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `range-hood-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `range-hood-noise` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `range-hood-door-problem` |
| 按键问题 | 按键, 触摸, 面板 | `range-hood-button-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `range-hood-light-not-working` |
| 清洁/除垢 | 清洁, 除垢, 钙化, 油污 | `range-hood-cleaning-descaling` |
| 吸力不足 | 吸力, 吸不干净 | `range-hood-weak-suction` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
