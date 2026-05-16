---
name: electric-water-heater-router
description: Route 电热水器 user faults to source-derived child skills.
---

# 电热水器 Device Router

## Source

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/电热水器_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_电热水器_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `electric-water-heater-no-power` |
| 加热异常 | 加热异常, 不加热, 加热慢, 加热过度, 加热不均 | `electric-water-heater-heating-abnormal` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `electric-water-heater-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `electric-water-heater-noise` |
| 按键问题 | 按键, 触摸, 面板 | `electric-water-heater-button-problem` |
| 漏水 | 漏水, 积水, 冷凝水 | `electric-water-heater-water-leak` |
| 水路/出水问题 | 出水, 不出水, 水量, 水压, 进水, 排水 | `electric-water-heater-water-output` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
