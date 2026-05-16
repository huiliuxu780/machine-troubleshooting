---
name: dishwasher-router
description: Route 洗碗机 user faults to source-derived child skills.
---

# 洗碗机 Device Router

## Source

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_洗碗机产品故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_洗碗机产品故障树_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `dishwasher-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `dishwasher-not-working` |
| 加热异常 | 加热异常, 不加热, 加热慢, 加热过度, 加热不均 | `dishwasher-heating-abnormal` |
| 显示异常 | 显示异常, 故障代码, E代码, E 代码, 异常显示, 显示 | `dishwasher-display-error` |
| 声音问题 | 声音, 噪音, 异响, 振动 | `dishwasher-noise` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `dishwasher-door-problem` |
| 按键问题 | 按键, 触摸, 面板 | `dishwasher-button-problem` |
| 漏水 | 漏水, 积水, 冷凝水 | `dishwasher-water-leak` |
| 水路/出水问题 | 出水, 不出水, 水量, 水压, 进水, 排水 | `dishwasher-water-output` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
