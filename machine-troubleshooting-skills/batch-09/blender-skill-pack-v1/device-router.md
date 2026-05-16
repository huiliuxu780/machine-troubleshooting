---
name: blender-router
description: Route 料理机/手持式搅拌棒 user faults to source-derived child skills.
---

# 料理机/手持式搅拌棒 Device Router

## Source

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/料理机 V _1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_料理机_V__1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `blender-no-power` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `blender-noise` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
