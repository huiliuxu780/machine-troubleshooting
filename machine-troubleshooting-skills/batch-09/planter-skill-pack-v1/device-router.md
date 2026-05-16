---
name: planter-router
description: Route 种植机 user faults to source-derived child skills.
---

# 种植机 Device Router

## Source

```yaml
source_batch: batch-09
source_file: zip-new-folder/新建文件夹/种植机V_1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_种植机V_1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 种子胶囊问题 | 种子胶囊问题, 胶囊贴纸, 收到的种子不符, 发错类型 | `planter-seed-capsule` |
| 种子不发芽 | 种子不发芽, 萌芽期, 18°-25°, 岩棉 | `planter-seed-not-germinating` |
| 植物异常或死亡 | 植物异常, 死亡, 枯萎, 生虫, 绿藻, 倒伏 | `planter-plant-abnormal` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
