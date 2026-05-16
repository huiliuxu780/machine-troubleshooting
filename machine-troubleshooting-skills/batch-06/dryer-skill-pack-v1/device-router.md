---
name: dryer-router
description: Route 干衣机 user faults to source-derived child skills.
---

# 干衣机 Device Router

## Source

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/6.干衣机故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_6.干衣机故障树_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `dryer-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `dryer-not-working` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `dryer-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `dryer-noise` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `dryer-door-problem` |
| 按键问题 | 按键, 触摸, 面板 | `dryer-button-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `dryer-light-not-working` |
| 漏水 | 漏水, 积水, 冷凝水 | `dryer-water-leak` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
