---
name: stand-mixer-router
description: Route 厨师机 user faults to source-derived child skills.
---

# 厨师机 Device Router

## Source

```yaml
source_batch: batch-07
source_file: zip-new-folder/新建文件夹/厨师机_V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_厨师机_V_1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `stand-mixer-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `stand-mixer-not-working` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `stand-mixer-noise` |
| 配件/附件 | 配件, 附件, 安装到位 | `stand-mixer-accessory` |
| 安装操作 | 安装, 拆卸, 操作指南 | `stand-mixer-installation-operation` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
