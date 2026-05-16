---
name: egg-beater-router
description: Route 打蛋器 user faults to source-derived child skills.
---

# 打蛋器 Device Router

## Source

```yaml
source_batch: batch-08
source_file: zip-new-folder/新建文件夹/打蛋器（已完成）V _1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_打蛋器_已完成_V__1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不工作/完全不运转 | 不工作, 完全不运转, 不运转 | `egg-beater-not-working` |
| 工作但不能正常打发 | 工作但不能正常打发, 不能正常打发, 搅拌 | `egg-beater-whipping-abnormal` |
| 声音问题 | 声音问题, 声音, 异响 | `egg-beater-noise` |
| 食物加工效果不好 | 食物加工效果不好 | `egg-beater-food-processing-poor` |
| 退桨键无法弹回/按下 | 退桨键无法弹回, 退桨键, 按下 | `egg-beater-eject-button-stuck` |
| 异味/焦糊味 | 异味, 焦糊味 | `egg-beater-smell-burnt` |
| 打发桨碰撞/晃动/变形 | 打发桨, 碰撞, 晃动, 变形 | `egg-beater-beater-attachment-damaged` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
