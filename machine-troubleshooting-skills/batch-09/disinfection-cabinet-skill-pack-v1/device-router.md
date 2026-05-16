---
name: disinfection-cabinet-router
description: Route 消毒柜 user faults to source-derived child skills.
---

# 消毒柜 Device Router

## Source

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/消毒柜故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_消毒柜故障树_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `disinfection-cabinet-not-working` |
| 报警 | 报警, 蜂鸣, 提示音 | `disinfection-cabinet-alarm` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `disinfection-cabinet-display-error` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `disinfection-cabinet-door-problem` |
| 按键问题 | 按键, 触摸, 面板 | `disinfection-cabinet-button-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `disinfection-cabinet-light-not-working` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
