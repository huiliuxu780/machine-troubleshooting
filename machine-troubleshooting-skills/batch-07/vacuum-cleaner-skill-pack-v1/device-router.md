---
name: vacuum-cleaner-router
description: Route 吸尘器 user faults to source-derived child skills.
---

# 吸尘器 Device Router

## Source

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/吸尘器 V _1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_吸尘器_V__1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `vacuum-cleaner-not-working` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `vacuum-cleaner-noise` |
| 吸力不足 | 吸力, 吸不干净 | `vacuum-cleaner-weak-suction` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
