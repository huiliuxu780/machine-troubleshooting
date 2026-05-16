---
name: warming-drawer-router
description: Route 暖碟抽屉 user faults to source-derived child skills.
---

# 暖碟抽屉 Device Router

## Source

```yaml
source_batch: batch-03
source_file: zip-1/1/GGN_暖碟(烹饪)抽屉故障树_V1.0.pptx
extracted_text: source-ppts/extracted-text/zip-1_1_GGN_暖碟_烹饪_抽屉故障树_V1.0.md
conversion_status: partial
```

## Routing Table

| User Signal | Source Keywords | Target Skill |
| --- | --- | --- |
| 不通电 | 不通电, 没电, 无电, 不显示 | `warming-drawer-no-power` |
| 不工作 | 不工作, 不启动, 通电不工作, 无法启动 | `warming-drawer-not-working` |
| 加热异常 | 加热异常, 不加热, 加热慢, 加热过度, 加热不均 | `warming-drawer-heating-abnormal` |
| 门问题 | 门打不开, 门关不上, 门关不严, 门体, 门 | `warming-drawer-door-problem` |
| 按键问题 | 按键, 触摸, 面板 | `warming-drawer-button-problem` |
| 照明灯不亮 | 照明灯, 灯不亮, 灯 | `warming-drawer-light-not-working` |

## Fallback

If multiple symptoms are present, first collect the device model, visible error code, power/display state, and the user's highest-priority symptom. If the route is still ambiguous, set `needs_manual_triage: true`.
