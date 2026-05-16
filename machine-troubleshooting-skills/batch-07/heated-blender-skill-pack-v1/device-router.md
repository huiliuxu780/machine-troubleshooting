---
name: heated-blender-router
description: Route 加热破壁机 user faults to source-derived child skills.
---

# 加热破壁机 Device Router

## Source

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/加热破壁机（已完成）V _1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_加热破壁机_已完成_V__1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `heated-blender-not-working` |
| 报警 | 报警, 蜂鸣, 提示音 | `heated-blender-alarm` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `heated-blender-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `heated-blender-noise` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
