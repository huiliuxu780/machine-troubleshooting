---
name: microwave-oven-router
description: Route 微波炉 user faults to source-derived child skills.
---

# 微波炉 Device Router

## Source

```yaml
source_batch: batch-05
source_file: zip-new-folder/新建文件夹/15-微波炉故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-new-folder_新建文件夹_15-微波炉故障树_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `microwave-oven-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `microwave-oven-not-working` |
| 加热异常 | 加热异常, 不加热, 加热慢, 加热过度, 加热不均 | `microwave-oven-heating-abnormal` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `microwave-oven-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `microwave-oven-noise` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `microwave-oven-door-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `microwave-oven-light-not-working` |
| 圆盘不转 | 圆盘不转, 圆盘转不动 | `microwave-oven-turntable-not-rotating` |
| 烧烤功能异常 | 烧烤, 烤熟, 焦糊 | `microwave-oven-grill-abnormal` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
