---
name: wine-cabinet-router
description: Route 酒柜 user faults to source-derived child skills.
---

# 酒柜 Device Router

## Source

```yaml
source_batch: batch-06
source_file: zip-new-folder/新建文件夹/4.酒柜故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_4.酒柜故障树_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不制冷 | 不制冷, 制冷差, 冷藏, 冷冻, 保鲜 | `wine-cabinet-no-cooling` |
| 报警 | 报警, 蜂鸣, 提示音 | `wine-cabinet-alarm` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `wine-cabinet-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `wine-cabinet-noise` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `wine-cabinet-door-problem` |
| 按键问题 | 按键, 触摸, 面板 | `wine-cabinet-button-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `wine-cabinet-light-not-working` |
| 漏水 | 漏水, 积水, 冷凝水 | `wine-cabinet-water-leak` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
