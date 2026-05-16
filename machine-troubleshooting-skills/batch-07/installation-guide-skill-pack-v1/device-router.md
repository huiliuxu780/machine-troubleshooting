---
name: installation-guide-router
description: Route 安装操作指南 user faults to source-derived child skills.
---

# 安装操作指南 Device Router

## Source

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/各产品组安装操作指南-new.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_各产品组安装操作指南-new.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 安装操作 | 安装, 拆卸, 操作指南 | `installation-guide-installation-operation` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门, 请问是西门子 | `installation-guide-door-problem` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
