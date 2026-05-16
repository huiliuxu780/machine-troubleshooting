---
name: oven-router
description: Route 烤箱 user faults to source-derived child skills.
---

# 烤箱 Device Router

## Source

```yaml
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/10-烤箱故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_10-烤箱故障树_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `oven-no-power` |
| 加热异常 | 加热异常, 不加热, 加热慢, 加热过度, 加热不均 | `oven-heating-abnormal` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `oven-display-error` |
| 按键问题 | 按键, 触摸, 面板 | `oven-button-problem` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
