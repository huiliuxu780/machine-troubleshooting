---
name: cookit-router
description: Route Cookit 智能烹饪机 user faults to source-derived child skills.
---

# Cookit 智能烹饪机 Device Router

## Source

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/Cookit智能烹饪机_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_Cookit智能烹饪机_1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `cookit-not-working` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `cookit-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `cookit-noise` |
| 配对/连接问题 | 配对, 连接, 联网, 无法连接, wifi, WiFi | `cookit-pairing-connection` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
