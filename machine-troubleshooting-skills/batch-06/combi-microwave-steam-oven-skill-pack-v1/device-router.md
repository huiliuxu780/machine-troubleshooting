---
name: combi-microwave-steam-oven-router
description: Route 微蒸烤三合一 user faults to source-derived child skills.
---

# 微蒸烤三合一 Device Router

## Source

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/16-微蒸烤（三合一）故障树_V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_16-微蒸烤_三合一_故障树_V_1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `combi-microwave-steam-oven-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `combi-microwave-steam-oven-not-working` |
| 加热异常 | 加热异常, 不加热, 加热慢, 加热过度, 加热不均 | `combi-microwave-steam-oven-heating-abnormal` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `combi-microwave-steam-oven-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `combi-microwave-steam-oven-noise` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `combi-microwave-steam-oven-door-problem` |
| 按键问题 | 按键, 触摸, 面板 | `combi-microwave-steam-oven-button-problem` |
| 漏水 | 漏水, 积水, 冷凝水 | `combi-microwave-steam-oven-water-leak` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
